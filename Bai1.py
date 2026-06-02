"""
1 Thứ tự tham số là: price,discount,shipping_fee
    => Giá trị 15000 được gán cho tham số discount.
    => Giá trị 0.1 được gán cho tham số shipping_fee.
2 Vì chương trình hiểu 15000 là tỷ lệ giảm giá, nên đã nhân với giá sản phẩm tạo ra một số cực lớn, dẫn tới kết quả âm.
3. không thể thực hiện : None + 5000
4 order_total có giá trị : None vì không có lệnh return nên tự trả về none
5 print(total): chỉ hiển thị không trả về kết quả hàm chỉ trả về none
    return total: Trả kết quả về nơi gọi hàm,có thể lưu vào biến để tiếp tục tính toán.
6 cần sửa print("Đã tính xong tổng tiền:", total) thành return total

"""

# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total


# Đơn hàng mua áo thun: Giá 100000, giảm giá 10%, phí ship 15000
order_total = calculate_final_price(100000, 0.1, 15000)

# Hệ thống cộng thêm 5000 phí đóng gói
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)