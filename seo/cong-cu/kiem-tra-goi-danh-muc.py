#!/usr/bin/env python3
"""Cổng kiểm tra gói danh mục (CSV 1 dòng, 18 cột, format plan v5).

Gồm cổng CTA cuối FAQ: bắt buộc có div.fv-faq-cta thật (không tính CSS
.fv-faq-cta trong <style>) nằm sau fv-faq-item cuối, kèm link Fancybox
hotline nguyên mẫu.

Chạy: python3 kiem-tra-goi-danh-muc.py <file.csv | thư-mục> [...]
Mã thoát 0 nếu không có FAIL, 1 nếu có FAIL, 2 nếu lỗi tham số/đường dẫn.
Chỉ dùng thư viện chuẩn Python 3.
"""

import argparse
import csv
import io
import json
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

COT_BAT_BUOC = ("MetaDescription", "ContentNew", "SchemaNew")
TOKEN_SHOWROOM = "[HE_THONG_SHOWROOM]"
THE_RONG = {"area", "base", "br", "col", "embed", "hr", "img", "input",
            "link", "meta", "param", "source", "track", "wbr"}


class Node:
    __slots__ = ("tag", "attrs", "children")

    def __init__(self, tag, attrs):
        self.tag = tag
        self.attrs = dict(attrs)
        self.children = []

    def classes(self):
        return (self.attrs.get("class") or "").split()

    def text(self):
        parts = []
        for child in self.children:
            if isinstance(child, str):
                parts.append(child)
            elif child.tag not in ("script", "style"):
                parts.append(child.text())
        return " ".join(parts)


class DomParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", [])
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in THE_RONG:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(Node(tag, attrs))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        if data.strip():
            self.stack[-1].children.append(data)


def parse_html(html_text):
    parser = DomParser()
    parser.feed(html_text or "")
    parser.close()
    return parser.root


def iter_nodes(node):
    for child in node.children:
        if isinstance(child, Node):
            yield child
            yield from iter_nodes(child)


def chuan_hoa(text):
    return re.sub(r"\s+", " ", text or "").strip()


class KetQua:
    def __init__(self, path):
        self.path = path
        self.cac_cong = []  # (mức, tên cổng, chi tiết)

    def them(self, muc, cong, chi_tiet):
        self.cac_cong.append((muc, cong, chi_tiet))

    def dem(self, muc):
        return sum(1 for m, _, _ in self.cac_cong if m == muc)

    @property
    def muc_tong(self):
        if self.dem("FAIL"):
            return "FAIL"
        if self.dem("WARN"):
            return "WARN"
        return "PASS"


def doc_csv(path):
    """Trả (có_bom, header, các_dòng_dữ_liệu, lỗi)."""
    raw = path.read_bytes()
    co_bom = raw.startswith(b"\xef\xbb\xbf")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        return co_bom, None, None, f"không giải mã được UTF-8: {exc}"
    rows = [r for r in csv.reader(io.StringIO(text, newline="")) if r]
    if not rows:
        return co_bom, [], [], "file rỗng, không có header"
    return co_bom, rows[0], rows[1:], None


def la_goi_danh_muc(header):
    return (header is not None and len(header) == 18
            and "ContentNew" in header and "SchemaNew" in header)


def cau_hoi_schema(schema_html):
    """Trả (danh sách câu hỏi, lỗi)."""
    khoi = re.findall(
        r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
        schema_html or "", flags=re.S | re.I)
    if not khoi:
        khoi = re.findall(r"<script[^>]*>(.*?)</script>",
                          schema_html or "", flags=re.S | re.I)
    if not khoi:
        return None, "không tìm thấy thẻ <script> JSON-LD trong SchemaNew"
    cau_hoi = []
    for doan in khoi:
        try:
            data = json.loads(doan.strip())
        except json.JSONDecodeError as exc:
            return None, f"JSON trong SchemaNew không hợp lệ: {exc}"
        def duyet(muc):
            if isinstance(muc, dict):
                if muc.get("@type") == "Question" and muc.get("name"):
                    cau_hoi.append(chuan_hoa(str(muc["name"])))
                for gia_tri in muc.values():
                    duyet(gia_tri)
            elif isinstance(muc, list):
                for gia_tri in muc:
                    duyet(gia_tri)

        duyet(data)
    if not cau_hoi:
        return None, "không tìm thấy Question nào trong JSON SchemaNew"
    return cau_hoi, None


def cau_hoi_hien_thi(root):
    """Trả (số fv-faq-item, danh sách câu hỏi trích được hoặc None từng mục)."""
    items = [n for n in iter_nodes(root) if "fv-faq-item" in n.classes()]
    cau_hoi = []
    for item in items:
        ung_vien = [n for n in iter_nodes(item) if "fv-faq-q" in n.classes()]
        if not ung_vien:
            ung_vien = [n for n in iter_nodes(item)
                        if n.tag in ("button", "h3", "h4")]
        cau_hoi.append(chuan_hoa(ung_vien[0].text()) if ung_vien else None)
    return len(items), cau_hoi


def kiem_faq(kq, root, schema_html):
    so_item, hien_thi = cau_hoi_hien_thi(root)
    schema, loi = cau_hoi_schema(schema_html)
    if loi:
        kq.them("FAIL", "FAQ hiển thị == SchemaNew", loi)
        return
    if so_item != len(schema):
        kq.them("FAIL", "FAQ hiển thị == SchemaNew",
                f"hiển thị {so_item} fv-faq-item, schema {len(schema)} Question")
        return
    if any(q is None for q in hien_thi):
        kq.them("PASS", "FAQ hiển thị == SchemaNew",
                f"{so_item} == {len(schema)} (chỉ so số lượng: không trích "
                "được câu hỏi hiển thị trong mọi fv-faq-item)")
        return
    lech = [(i + 1, a, b) for i, (a, b) in enumerate(zip(hien_thi, schema))
            if a != b]
    if lech:
        chi_tiet = "; ".join(
            f"câu {i}: hiển thị {a!r} != schema {b!r}" for i, a, b in lech)
        kq.them("FAIL", "FAQ hiển thị == SchemaNew",
                f"số lượng {so_item} == {len(schema)} nhưng lệch nội dung: "
                + chi_tiet)
    else:
        kq.them("PASS", "FAQ hiển thị == SchemaNew",
                f"{so_item} fv-faq-item == {len(schema)} Question, "
                "câu hỏi khớp từng câu")


def loi_link_hotline(cta):
    """Danh sách lỗi của link Fancybox hotline trong một khối CTA."""
    links = [n for n in iter_nodes(cta) if n.tag == "a"]
    if not links:
        return ["không có thẻ <a> link Fancybox hotline trong CTA"]
    loi_tot_nhat = None
    for link in links:
        loi = []
        if "data-fancybox" not in link.attrs:
            loi.append('thiếu thuộc tính data-fancybox')
        if link.attrs.get("data-modal") != "true":
            loi.append('data-modal phải là "true" (đang là '
                       f'{link.attrs.get("data-modal")!r})')
        if link.attrs.get("data-src") != "#trueModal":
            loi.append('data-src phải là "#trueModal" (đang là '
                       f'{link.attrs.get("data-src")!r})')
        if link.attrs.get("href") != "javascript:;":
            loi.append('href phải là "javascript:;" (đang là '
                       f'{link.attrs.get("href")!r})')
        if "nofollow" not in (link.attrs.get("rel") or "").split():
            loi.append('rel phải chứa nofollow (đang là '
                       f'{link.attrs.get("rel")!r})')
        if not loi:
            return []
        if loi_tot_nhat is None or len(loi) < len(loi_tot_nhat):
            loi_tot_nhat = loi
    return loi_tot_nhat


def kiem_cta_cuoi_faq(kq, root):
    # Thứ tự DOM (preorder) + khoảng subtree: CTA phải bắt đầu sau khi
    # fv-faq-item cuối kết thúc hẳn (không nằm lồng trong mục FAQ cuối).
    # Chỉ thẻ div thật mới thành node; CSS .fv-faq-cta trong <style> là
    # text node nên không bị tính nhầm.
    nodes = list(iter_nodes(root))
    vi_tri = {id(n): i for i, n in enumerate(nodes)}

    def het_subtree(node):
        return vi_tri[id(node)] + sum(1 for _ in iter_nodes(node))

    items = [n for n in nodes if "fv-faq-item" in n.classes()]
    ctas = [n for n in nodes
            if n.tag == "div" and "fv-faq-cta" in n.classes()]
    if not items:
        kq.them("FAIL", "CTA cuối FAQ",
                "không có fv-faq-item nào trong ContentNew nên không xác "
                "định được vị trí CTA cuối FAQ")
        return
    moc = het_subtree(items[-1])
    sau_faq = [n for n in ctas if vi_tri[id(n)] > moc]
    if not sau_faq:
        kq.them("FAIL", "CTA cuối FAQ",
                f"không có div.fv-faq-cta nào nằm sau fv-faq-item cuối "
                f"(mục {len(items)}/{len(items)}) trong ContentNew; "
                f"tổng {len(ctas)} div.fv-faq-cta trong bài (CTA giữa bài "
                "không tính, CSS .fv-faq-cta trong <style> không tính)")
        return
    loi_theo_cta = [loi_link_hotline(cta) for cta in sau_faq]
    if any(not loi for loi in loi_theo_cta):
        kq.them("PASS", "CTA cuối FAQ",
                f"div.fv-faq-cta nằm sau fv-faq-item cuối "
                f"(mục {len(items)}/{len(items)}), link Fancybox hotline "
                'nguyên mẫu (data-fancybox, data-modal="true", '
                'data-src="#trueModal", href="javascript:;", '
                "rel chứa nofollow)")
    else:
        chi_tiet = "; ".join(
            f"CTA sau FAQ thứ {i + 1}: " + ", ".join(loi)
            for i, loi in enumerate(loi_theo_cta))
        kq.them("FAIL", "CTA cuối FAQ",
                "có div.fv-faq-cta sau fv-faq-item cuối nhưng link "
                f"Fancybox hotline sai/thiếu — {chi_tiet}")


def kiem_toc(kq, root):
    h2s = [n for n in iter_nodes(root) if n.tag == "h2"]
    ids = [n.attrs["id"] for n in h2s if n.attrs.get("id")]
    trung = [i for i, c in Counter(ids).items() if c > 1]
    anchors = []
    for n in iter_nodes(root):
        href = n.attrs.get("href") or ""
        if href.startswith("#") and len(href) > 1:
            anchors.append(href[1:])
    gay = [a for a in anchors if a not in ids]
    van_de = []
    if gay:
        van_de.append("anchor gãy (không có id trên H2): "
                      + ", ".join("#" + a for a in gay))
    if trung:
        van_de.append("id H2 trùng: " + ", ".join(trung))
    if van_de:
        kq.them("FAIL", "TOC anchor", "; ".join(van_de))
    else:
        kq.them("PASS", "TOC anchor",
                f"{len(anchors)} anchor href=\"#...\" đều trỏ tới id H2, "
                f"{len(ids)} id H2 không trùng "
                f"({len(h2s)} H2, H2 tiêu đề đầu không id là đúng chuẩn)")


def doan_dau_sau_h2(root):
    """[(tiêu đề H2, số từ đoạn đầu hoặc None)] — bỏ qua TOC/bảng đứng trước."""
    ket_qua = []
    trang_thai = {"h2": None, "xong": True}

    def duyet(node, bo_qua):
        for child in node.children:
            if not isinstance(child, Node):
                continue
            if child.tag == "h2":
                trang_thai["h2"] = chuan_hoa(child.text())
                trang_thai["xong"] = False
                ket_qua.append([trang_thai["h2"], None])
                continue
            skip = bo_qua or child.tag in ("table", "script", "style") \
                or "fv-toc" in child.classes()
            if (child.tag == "p" and not skip
                    and trang_thai["h2"] is not None
                    and not trang_thai["xong"]):
                ket_qua[-1][1] = len(chuan_hoa(child.text()).split())
                trang_thai["xong"] = True
                continue
            duyet(child, skip)

    duyet(root, False)
    return ket_qua


def kiem_goi(path, tu_khoa_nganh, nguong_toi_thieu):
    kq = KetQua(path)
    co_bom, header, dong, loi = doc_csv(path)
    if loi:
        kq.them("FAIL", "Định dạng file", loi)
        return kq
    van_de = []
    if co_bom:
        van_de.append("file có BOM UTF-8")
    if len(header) != 18:
        van_de.append(f"header {len(header)} cột, cần đúng 18")
    thieu = [c for c in COT_BAT_BUOC if c not in header]
    if thieu:
        van_de.append("thiếu cột: " + ", ".join(thieu))
    if len(dong) != 1:
        van_de.append(f"{len(dong)} dòng dữ liệu, cần đúng 1")
    elif len(dong[0]) != len(header):
        van_de.append(f"dòng dữ liệu {len(dong[0])} cột, "
                      f"header {len(header)} cột")
    if van_de:
        kq.them("FAIL", "Định dạng file", "; ".join(van_de))
        if thieu or len(dong) != 1:
            return kq
    else:
        kq.them("PASS", "Định dạng file",
                "UTF-8 không BOM, 18 cột, 1 dòng dữ liệu")

    du_lieu = dict(zip(header, dong[0]))
    content = du_lieu.get("ContentNew") or ""
    root = parse_html(content)

    kiem_faq(kq, root, du_lieu.get("SchemaNew") or "")
    kiem_cta_cuoi_faq(kq, root)

    meta = (du_lieu.get("MetaDescription") or "").strip()
    muc = "PASS" if 150 <= len(meta) <= 160 else "FAIL"
    kq.them(muc, "MetaDescription", f"{len(meta)} ký tự (cần 150–160)")

    kiem_toc(kq, root)

    so_style = len(re.findall(r"(?<![-\w])style\s*=", content, flags=re.I))
    kq.them("PASS" if so_style == 0 else "FAIL", "Inline style",
            f"{so_style} lần style= trong ContentNew (cần 0)")

    van_ban = chuan_hoa(root.text())
    mau = r"\s+".join(re.escape(p) for p in tu_khoa_nganh.split())
    so_lan = len(re.findall(mau, van_ban, flags=re.I)) if mau else 0
    kq.them("PASS" if so_lan >= nguong_toi_thieu else "FAIL",
            "Từ khóa ngành",
            f"cụm {tu_khoa_nganh!r} xuất hiện {so_lan} lần trong văn bản "
            f"hiển thị ContentNew (ngưỡng tối thiểu {nguong_toi_thieu})")

    warn = [(tieu_de, so_tu) for tieu_de, so_tu in doan_dau_sau_h2(root)
            if so_tu is None or not 25 <= so_tu <= 90]
    if warn:
        chi_tiet = "; ".join(
            f"H2 {t!r}: " + ("không có đoạn văn đầu" if s is None
                             else f"{s} từ")
            for t, s in warn)
        kq.them("WARN", "Khối trả lời đầu H2",
                f"ngoài khoảng 25–90 từ — {chi_tiet}")
    else:
        kq.them("PASS", "Khối trả lời đầu H2",
                "mọi H2 có đoạn đầu 25–90 từ")

    so_token = content.count(TOKEN_SHOWROOM)
    kq.them("PASS" if so_token == 1 else "FAIL", "Token showroom",
            f"{TOKEN_SHOWROOM} xuất hiện {so_token} lần trong ContentNew "
            "(cần đúng 1)")
    return kq


def thu_thap(duong_dan):
    """Trả (danh sách file gói, danh sách (file, lý do bỏ qua), lỗi)."""
    goi, bo_qua = [], []
    for raw in duong_dan:
        path = Path(raw).expanduser()
        if path.is_file():
            goi.append(path)
        elif path.is_dir():
            for csv_path in sorted(path.rglob("*.csv")):
                _, header, dong, loi = doc_csv(csv_path)
                if loi or not la_goi_danh_muc(header):
                    bo_qua.append((csv_path, "header không phải gói danh "
                                   "mục 18 cột có ContentNew/SchemaNew"))
                elif len(dong) != 1:
                    # CSV kế hoạch nhiều dòng cùng format plan v5, không
                    # phải gói 1 dòng; file chỉ định trực tiếp vẫn bị kiểm.
                    bo_qua.append((csv_path, f"CSV {len(dong)} dòng dữ liệu "
                                   "cùng format plan v5 (kế hoạch), không "
                                   "phải gói 1 dòng"))
                else:
                    goi.append(csv_path)
        else:
            return None, None, f"đường dẫn không tồn tại: {raw}"
    return goi, bo_qua, None


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Kiểm tra gói danh mục CSV (18 cột, 1 dòng, plan v5).")
    parser.add_argument("duong_dan", nargs="+", metavar="DUONG_DAN",
                        help="file CSV gói, hoặc thư mục (tìm đệ quy gói "
                             "danh mục, bỏ qua CSV khác)")
    parser.add_argument("--tu-khoa-nganh", default="chế biến gỗ",
                        help='cụm từ khóa ngành cần đếm (mặc định: '
                             '"chế biến gỗ")')
    parser.add_argument("--nguong-toi-thieu", type=int, default=4,
                        help="số lần tối thiểu của cụm từ khóa ngành "
                             "(mặc định: 4)")
    args = parser.parse_args(argv)

    goi, bo_qua, loi = thu_thap(args.duong_dan)
    if loi:
        print(f"LỖI: {loi}", file=sys.stderr)
        return 2
    for path, ly_do in bo_qua:
        print(f"BỎ QUA: {path} — {ly_do}")
    if not goi:
        print("LỖI: không tìm thấy gói danh mục nào để kiểm.",
              file=sys.stderr)
        return 2

    ket_qua = [kiem_goi(p, args.tu_khoa_nganh, args.nguong_toi_thieu)
               for p in goi]
    for kq in ket_qua:
        print(f"\n=== {kq.path} ===")
        for muc, cong, chi_tiet in kq.cac_cong:
            print(f"[{muc}] {cong}: {chi_tiet}")
        print(f"=> Gói: {kq.muc_tong} "
              f"({kq.dem('PASS')} PASS, {kq.dem('WARN')} WARN, "
              f"{kq.dem('FAIL')} FAIL)")

    tong = {m: sum(k.dem(m) for k in ket_qua)
            for m in ("PASS", "WARN", "FAIL")}
    so_goi_fail = sum(1 for k in ket_qua if k.dem("FAIL"))
    print(f"\n=== TỔNG KẾT: {len(ket_qua)} gói, {so_goi_fail} gói có FAIL; "
          f"cổng: {tong['PASS']} PASS, {tong['WARN']} WARN, "
          f"{tong['FAIL']} FAIL ===")
    return 1 if tong["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
