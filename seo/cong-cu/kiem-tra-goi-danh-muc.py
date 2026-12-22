#!/usr/bin/env python3
"""Cổng kiểm tra gói danh mục (CSV 1 dòng, 18 cột, format plan v5).

Gồm cổng CTA cuối FAQ và các cổng WARN cấu trúc A–K (chốt 22/12/2026:
định nghĩa/phân định, ma trận không-phù-hợp, yếu tố báo giá, nguồn dữ
kiện/ảnh bàn giao, bảng không gộp ô, trần độ dài — WARN, không FAIL
ngược gói cũ). Cổng CTA cuối FAQ: bắt buộc có div.fv-faq-cta thật (không tính CSS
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

# "hành trình" trần không đưa vào danh sách từ sáo: trong ngành máy nó là
# thuật ngữ kỹ thuật (hành trình phôi/bàn máy), đo baseline 15/12 cho thấy
# 10/10 lần xuất hiện đều là nghĩa kỹ thuật.
# Cổng "Dấu hiệu văn phong AI" (mức WARN, chốt 15/12/2026 theo
# Wikipedia:Signs of AI writing — danh sách mô tả, không phải quy tắc:
# một dấu hiệu đơn lẻ không kết luận, chỉ cảnh báo khi mật độ cụm cao).
TU_SAO = (
    "then chốt", "vượt trội", "toàn diện", "nâng tầm", "tối ưu hóa",
    "giải pháp hoàn hảo", "đóng vai trò quan trọng", "không thể thiếu",
    "khẳng định vị thế", "dấu ấn", "hành trình phát triển",
    "bức tranh toàn cảnh",
    "đẳng cấp", "tiên phong", "đột phá", "cách mạng hóa",
    "xu hướng tất yếu", "lựa chọn hàng đầu", "chất lượng đỉnh cao",
    "trải nghiệm tuyệt vời", "sức mạnh vượt trội", "đồng hành cùng",
    "kiến tạo", "bứt phá",
)
MAU_DOI_LAP = (
    r"không chỉ\b[^.!?]{0,120}?\bmà còn\b",
    r"không phải\b[^.!?]{0,120}?\bmà là\b",
)
CUM_GAN_NGUON_MO_HO = (
    "chuyên gia cho rằng", "chuyên gia nhận định", "báo cáo ngành",
    "nhiều xưởng đánh giá", "giới chuyên môn đánh giá",
    "các chuyên gia đánh giá",
)
CUM_QUAN_HE_MO_HO = ("có liên quan đến", "gắn liền với", "liên quan mật thiết")
CUM_DAU_VET_CHATBOT = (
    "hy vọng bài viết", "hy vọng thông tin này",
    "tính đến lần cập nhật kiến thức", "thông tin còn hạn chế",
    "chưa được ghi nhận rộng rãi", "dựa trên thông tin hiện có",
    "utm_source=chatgpt",
)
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


MO_DAU_MO_HO = ("đây là", "đây chính là", "nó ", "điều này", "việc này",
                 "chúng ", "họ ", "cái này", "thứ này")


def kiem_doan_trich_doc_lap(kq, root):
    """WARN khi đoạn đầu H2 mở đầu đại từ chỉ định mơ hồ (mục 3.5, 20/12)."""
    van_de = []
    trang_thai = {"h2": None, "xong": True}

    def duyet(node, bo_qua):
        for child in node.children:
            if not isinstance(child, Node):
                continue
            if child.tag == "h2":
                trang_thai["h2"] = chuan_hoa(child.text())
                trang_thai["xong"] = False
                continue
            skip = bo_qua or child.tag in ("table", "script", "style") \
                or "fv-toc" in child.classes()
            if (child.tag == "p" and not skip
                    and trang_thai["h2"] is not None
                    and not trang_thai["xong"]):
                text = chuan_hoa(child.text()).lower()
                if text.startswith(MO_DAU_MO_HO):
                    van_de.append(trang_thai["h2"])
                trang_thai["xong"] = True
                continue
            duyet(child, skip)

    duyet(root, False)
    if van_de:
        kq.them("WARN", "Đoạn trích đứng độc lập",
                "đoạn đầu H2 mở đầu đại từ mơ hồ, kiểm tay danh từ neo: "
                + "; ".join(van_de))
    else:
        kq.them("PASS", "Đoạn trích đứng độc lập",
                "không đoạn đầu H2 nào mở đầu đại từ chỉ định mơ hồ")


def _dem_cum(van_ban_thuong, cac_cum):
    """[(cụm, số lần)] chỉ cụm xuất hiện, đếm không phân biệt hoa thường."""
    ket_qua = []
    for cum in cac_cum:
        mau = r"\s+".join(re.escape(p) for p in cum.split())
        so_lan = len(re.findall(mau, van_ban_thuong))
        if so_lan:
            ket_qua.append((cum, so_lan))
    return ket_qua


def kiem_dau_hieu_ai(kq, root, content, nguong_diem_ai):
    van_ban = chuan_hoa(root.text())
    thuong = van_ban.lower()
    so_tu = max(len(van_ban.split()), 1)
    theo_1000 = 1000.0 / so_tu

    sao = _dem_cum(thuong, TU_SAO)
    tong_sao = sum(n for _, n in sao)
    doi_lap = sum(len(re.findall(mau, thuong)) for mau in MAU_DOI_LAP)
    gan_nguon = _dem_cum(thuong, CUM_GAN_NGUON_MO_HO)
    tong_gan_nguon = sum(n for _, n in gan_nguon)
    quan_he = _dem_cum(thuong, CUM_QUAN_HE_MO_HO)
    tong_quan_he = sum(n for _, n in quan_he)
    so_dam = sum(1 for n in iter_nodes(root) if n.tag in ("strong", "b"))
    dam_1000 = so_dam * theo_1000
    gach_dai = van_ban.count("—")
    # Placeholder [ ... ] còn sót; token CMS dạng [CHU_HOA_GACH_DUOI]
    # (vd [HE_THONG_SHOWROOM]) là chuẩn, không tính.
    placeholder = [p for p in re.findall(r"\[[^\[\]]{1,80}\]", content)
                   if not re.fullmatch(r"\[[A-Z0-9_]+\]", p)]
    chatbot = _dem_cum(thuong, CUM_DAU_VET_CHATBOT)
    tong_chatbot = sum(n for _, n in chatbot)

    diem = (tong_sao * theo_1000 * 2
            + doi_lap * 2
            + tong_gan_nguon * 2
            + tong_quan_he * 1
            + max(0.0, dam_1000 - 10)
            + max(0, gach_dai - 4) * 0.5
            + len(placeholder) * 5
            + tong_chatbot * 5)

    def liet_ke(cac_cum):
        return ", ".join(f"{cum}×{n}" for cum, n in cac_cum) or "0"

    chi_tiet = (
        f"điểm {diem:.1f} (ngưỡng WARN {nguong_diem_ai:g}); "
        f"từ sáo {tong_sao} lần ({tong_sao * theo_1000:.1f}/1.000 từ: "
        f"{liet_ke(sao)}); đối lập phủ định {doi_lap}; "
        f"gán nguồn mơ hồ {tong_gan_nguon} ({liet_ke(gan_nguon)}; "
        "kiểm tay xem có nguồn cụ thể kèm theo không); "
        f"quan hệ mơ hồ {tong_quan_he} ({liet_ke(quan_he)}); "
        f"in đậm {so_dam} thẻ ({dam_1000:.1f}/1.000 từ); "
        f"gạch dài — {gach_dai} lần; "
        f"placeholder {len(placeholder)}"
        + (f" ({', '.join(placeholder[:5])})" if placeholder else "")
        + f"; dấu vết chatbot/miễn trừ {tong_chatbot} "
        f"({liet_ke(chatbot)}); bài {so_tu} từ")
    kq.them("WARN" if diem >= nguong_diem_ai else "PASS",
            "Dấu hiệu văn phong AI", chi_tiet)


def kiem_cau_truc_ak(kq, root, content):
    """Cổng WARN cấu trúc A–K (22/12/2026); không bao giờ FAIL."""
    van_ban = chuan_hoa(root.text()).lower()
    h2s = [chuan_hoa(n.text()).lower() for n in iter_nodes(root)
           if n.tag == "h2"]
    # A: khối định nghĩa/phân định trước TOC — dấu hiệu: "là gì" hoặc
    # "khác" + "ở" trong 800 từ đầu, hoặc H2 chứa "là gì".
    dau = " ".join(van_ban.split()[:800])
    co_dinh_nghia = ("là gì" in dau or any("là gì" in h for h in h2s))
    kq.them("PASS" if co_dinh_nghia else "WARN",
            "Định nghĩa + phân định (A)",
            "có dấu hiệu khối định nghĩa đầu bài" if co_dinh_nghia else
            "chưa thấy khối định nghĩa/phân định đầu bài (mục 2.1 khối 1b)")
    # B: ma trận không-phù-hợp
    co_b = "không phù hợp" in van_ban
    kq.them("PASS" if co_b else "WARN", "Ma trận không-phù-hợp (B)",
            "có cột/mục không-phù-hợp" if co_b else
            "chưa thấy 'không phù hợp khi/loại trừ' trong bảng so sánh")
    # C: yếu tố báo giá
    co_c = "báo giá" in van_ban
    kq.them("PASS" if co_c else "WARN", "Yếu tố báo giá (C)",
            "có nội dung yếu tố báo giá" if co_c else
            "chưa thấy khối yếu tố cấu thành báo giá (khối 10b)")
    # D: nguồn dữ kiện + ảnh bàn giao caption
    co_nguon = "nguồn dữ kiện" in van_ban or "kiểm chứng" in van_ban
    kq.them("PASS" if co_nguon else "WARN", "Nguồn dữ kiện (D)",
            "có khối nguồn dữ kiện/kiểm chứng" if co_nguon else
            "chưa thấy khối nguồn dữ kiện cuối bài (mục 4.1)")
    if any("bàn giao" in h for h in h2s):
        imgs = [n for n in iter_nodes(root) if n.tag == "img"]
        thieu_alt = [n for n in imgs if not (n.attrs.get("alt") or "").strip()]
        kq.them("WARN" if thieu_alt else "PASS", "Ảnh bàn giao (D)",
                f"có mục bàn giao; {len(imgs)} ảnh, {len(thieu_alt)} ảnh "
                "thiếu alt — kiểm tay caption model + địa phương, ≤3 ảnh "
                "bàn giao thật")
    # E: bảng không gộp ô
    gop = len(re.findall(r"rowspan|colspan", content, flags=re.I))
    kq.them("PASS" if gop == 0 else "WARN", "Bảng không gộp ô (E)",
            f"{gop} lần rowspan/colspan trong ContentNew (chuẩn: 0)")
    # K: trần độ dài — WARN khi vượt 4.500 từ (brief ghi khoảng dự kiến)
    so_tu = len(van_ban.split())
    kq.them("WARN" if so_tu > 4500 else "PASS", "Trần độ dài (K)",
            f"bài {so_tu} từ" + (" — vượt 4.500, brief phải ghi lý do dữ "
            "kiện (mục 2)" if so_tu > 4500 else ""))


def kiem_goi(path, tu_khoa_nganh, nguong_toi_thieu, nguong_diem_ai=10):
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

    kiem_doan_trich_doc_lap(kq, root)
    kiem_dau_hieu_ai(kq, root, content, nguong_diem_ai)
    kiem_cau_truc_ak(kq, root, content)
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
    parser.add_argument("--nguong-diem-ai", type=float, default=10,
                        help="ngưỡng điểm dấu hiệu văn phong AI để WARN "
                             "(mặc định: 10; cổng này không bao giờ FAIL)")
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

    ket_qua = [kiem_goi(p, args.tu_khoa_nganh, args.nguong_toi_thieu,
                        args.nguong_diem_ai)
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
