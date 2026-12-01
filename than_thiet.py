"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # Chuẩn hóa sang list mới để giữ nguyên list buyers đầu vào (tốn thêm bộ nhớ O(n))
    cleaned = [b.strip().upper() for b in buyers]
    result = []
    # Mỗi vòng lặp gọi count() duyệt lại toàn bộ list -> thời gian O(n^2)
    for code in cleaned:
        if cleaned.count(code) >= min_orders and code not in result:
            result.append(code)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với loyal_customers nhưng nhanh hơn khi danh sách dài."""
    if not buyers:
        return []
    # Chuẩn hóa và sắp xếp tăng dần để các mã giống nhau đứng cạnh nhau -> O(n log n) thời gian, O(n) bộ nhớ
    cleaned = sorted(b.strip().upper() for b in buyers)
    result = []
    current_code = cleaned[0]
    count = 1
    # Duyệt 1 lần từ đầu đến cuối để đếm từng nhóm mã liên tiếp -> O(n)
    for code in cleaned[1:]:
        if code == current_code:
            count += 1
        else:
            if count >= min_orders:
                result.append(current_code)
            current_code = code
            count = 1
    if count >= min_orders:
        result.append(current_code)
    return result


if __name__ == "__main__":
    test_cases = [
        (["KH01", "KH01"], 2),
        (["kh01 ", "KH01", " kh01"], 2),
        ([" kh02 ", " kh02 ", " kh02 "], 2),
        (["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"], 2),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        (["KH01", "KH02", "KH01", "KH03", "KH01"], 2),
    ]
    for i, (buyers, min_orders) in enumerate(test_cases, 1):
        print(f"Bộ {i}: buyers={buyers}, min_orders={min_orders}")
        print("  loyal_customers     :", loyal_customers(buyers, min_orders))
        print("  loyal_customers_fast:", loyal_customers_fast(buyers, min_orders))
