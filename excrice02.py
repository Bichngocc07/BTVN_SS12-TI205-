# Khởi tạo cơ sở dữ liệu danh sách tài khoản tiết kiệm TechBank ban đầu
saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 5.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("\n" + "="*50)
    print("  HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK  ")
    print("==================================================")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán tài khoản sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")
    print("==================================================")
    
    choice_str = input("> Mời bạn chọn chức năng (1-7): ").strip()
    print("-" * 50)
    
    # --- BẪY 8: Menu Validation ---
    if choice_str not in ["1", "2", "3", "4", "5", "6", "7"]:
        print("[LỖI] Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
        
    choice = int(choice_str)
    
    # =========================================================================
    # CHỨC NĂNG 1: XEM DANH SÁCH SỔ TIẾT KIỆM
    # =========================================================================
    if choice == 1:
        if len(saving_accounts) == 0:
            print("Danh sách sổ tiết kiệm hiện đang trống.")
        else:
            print("DANH SÁCH SỔ TIẾT KIỆM HIỆN TẠI:")
            for i in range(len(saving_accounts)):
                acc = saving_accounts[i]
                print(f"{i+1}. Mã sổ: {acc['account_id']} | Khách hàng: {acc['customer_name']} | Gốc: {acc['balance']:,}đ | Kỳ hạn: {acc['term_months']} tháng | Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")
                
    # =========================================================================
    # CHỨC NĂNG 2: MỞ SỔ TIẾT KIỆM MỚI
    # =========================================================================
    elif choice == 2:
        print("--- MỞ SỔ TIẾT KIỆM MỚI ---")
        new_id = input("Nhập mã số sổ mới: ").strip().upper()
        
        # --- BẪY 1: Kiểm tra trùng mã số sổ ---
        is_duplicate = False
        for acc in saving_accounts:
            if acc["account_id"] == new_id:
                is_duplicate = True
                break
        if is_duplicate:
            print("[LỖI] Mã số sổ tiết kiệm đã tồn tại!")
            continue
            
        new_name = input("Nhập tên khách hàng: ").strip()
        # --- BẪY 2: Tên khách hàng bị bỏ trống ---
        if new_name == "":
            print("[LỖI] Tên khách hàng không được để trống!")
            continue
            
        balance_input = input("Nhập số tiền gửi gốc: ").strip()
        term_input = input("Nhập kỳ hạn gửi (tháng): ").strip()
        rate_input = input("Nhập lãi suất năm (%): ").strip()
        
        # --- BẪY 3 & BẪY 4: Kiểm tra định dạng số dương cho tài chính ---
        if not balance_input.isdigit() or int(balance_input) <= 0:
            print("[LỖI] Số tiền gửi hoặc kỳ hạn không hợp lệ!")
            continue
        if not term_input.isdigit() or int(term_input) <= 0:
            print("[LỖI] Số tiền gửi hoặc kỳ hạn không hợp lệ!")
            continue
            
        # Kiểm tra lãi suất hợp lệ (chấp nhận số thập phân dương)
        # Thay thế dấu chấm một lần để check chuỗi số thập phân qua .isdigit()
        if rate_input.replace(".", "", 1).isdigit() and float(rate_input) > 0:
            new_rate = float(rate_input)
        else:
            print("[LỖI] Lãi suất không hợp lệ!")
            continue
            
        # Thêm mới tài khoản vào kho dữ liệu cơ sở
        new_acc = {
            "account_id": new_id,
            "customer_name": new_name.title(),
            "balance": int(balance_input),
            "term_months": int(term_input),
            "interest_rate": new_rate,
            "status": "active"
        }
        saving_accounts.append(new_acc)
        print(f"Mở sổ tiết kiệm {new_id} cho khách hàng {new_acc['customer_name']} thành công!")

    # =========================================================================
    # CHỨC NĂNG 3: CẬP NHẬT THÔNG TIN SỔ TIẾT KIỆM
    # =========================================================================
    elif choice == 3:
        print("--- CẬP NHẬT THÔNG TIN SỔ TIẾT KIỆM ---")
        search_id = input("Nhập mã số sổ cần cập nhật: ").strip().upper()
        
        found_acc = None
        for acc in saving_accounts:
            if acc["account_id"] == search_id:
                found_acc = acc
                break
                
        # --- BẪY 5: Cập nhật mã sổ không tồn tại ---
        if found_acc is None:
            print("[LỖI] Không tìm thấy mã số sổ tiết kiệm!")
            continue
            
        # --- BẪY 6: Ngăn chặn sửa sổ đã tất toán ---
        if found_acc["status"] == "closed":
            print("[LỖI] Không thể thao tác cập nhật vì tài khoản sổ tiết kiệm đã tất toán!")
            continue
            
        # Nếu hợp lệ, tiến hành nhập thông tin mới (bấm Enter để bỏ qua không sửa)
        update_name = input("Nhập tên khách hàng mới (Enter để bỏ qua): ").strip()
        update_balance = input("Nhập số tiền gốc mới (Enter để bỏ qua): ").strip()
        update_term = input("Nhập kỳ hạn mới (Enter để bỏ qua): ").strip()
        update_rate = input("Nhập lãi suất mới (Enter để bỏ qua): ").strip()
        
        if update_name != "":
            found_acc["customer_name"] = update_name.title()
        if update_balance != "" and update_balance.isdigit() and int(update_balance) > 0:
            found_acc["balance"] = int(update_balance)
        if update_term != "" and update_term.isdigit() and int(update_term) > 0:
            found_acc["term_months"] = int(update_term)
        if update_rate != "" and update_rate.replace(".", "", 1).isdigit() and float(update_rate) > 0:
            found_acc["interest_rate"] = float(update_rate)
            
        print(f"Cập nhật thông tin sổ {search_id} thành công!")

    # =========================================================================
    # CHỨC NĂNG 4: TẤT TOÁN TÀI KHOẢN SỔ TIẾT KIỆM
    # =========================================================================
    elif choice == 4:
        print("--- TẤT TOÁN TÀI KHOẢN SỔ TIẾT KIỆM ---")
        close_id = input("Nhập mã số sổ muốn tất toán: ").strip().upper()
        
        found_acc = None
        for acc in saving_accounts:
            if acc["account_id"] == close_id:
                found_acc = acc
                break
                
        if found_acc is None:
            print("[LỖI] Không tìm thấy mã số sổ tiết kiệm!")
            continue
        if found_acc["status"] == "closed":
            print("[LỖI] Không thể thao tác tất toán vì tài khoản sổ tiết kiệm đã tất toán!")
            continue
            
        # Chuyển trạng thái hoạt động vòng đời sang closed
        found_acc["status"] = "closed"
        print(f" Đã tất toán thành công sổ {close_id}. Trạng thái tài khoản đổi sang: CLOSED.")

    # =========================================================================
    # CHỨC NĂNG 5: TÍNH LÃI DỰ KIẾN KHI ĐẾN HẠN
    # =========================================================================
    elif choice == 5:
        print("--- TÍNH LÃI DỰ KIẾN KHI ĐẾN HẠN ---")
        calc_id = input("Nhập mã số sổ cần tính lãi: ").strip().upper()
        
        found_acc = None
        for acc in saving_accounts:
            if acc["account_id"] == calc_id:
                found_acc = acc
                break
                
        if found_acc is None:
            print("[LỖI] Không tìm thấy mã số sổ tiết kiệm!")
            continue
            
        # Công thức: Tiền lãi = gốc * lãi_suất / 100 * kỳ_hạn / 12
        interest = (found_acc["balance"] * found_acc["interest_rate"] / 100 * found_acc["term_months"]) / 12
        total_receive = found_acc["balance"] + interest
        
        print(f"📊 KẾT QUẢ TÍNH LÃI ĐẾN HẠN SỔ [{calc_id}]:")
        print(f" - Khách hàng   : {found_acc['customer_name']}")
        print(f" - Số tiền gốc  : {found_acc['balance']:,} VNĐ")
        print(f" - Tiền lãi nhận: {interest:,} VNĐ")
        print(f" -> TỔNG TIỀN NHẬN VỀ: {total_receive:,} VNĐ")

    # =========================================================================
    # CHỨC NĂNG 6: KIỂM TRA ĐIỀU KIỆN RÚT TRƯỚC HẠN
    # =========================================================================
    elif choice == 6:
        print("--- KIỂM TRA ĐIỀU KIỆN RÚT TRƯỚC HẠN ---")
        check_id = input("Nhập mã số sổ cần rút trước hạn: ").strip().upper()
        
        found_acc = None
        for acc in saving_accounts:
            if acc["account_id"] == check_id:
                found_acc = acc
                break
                
        if found_acc is None:
            print("[LỖI] Không tìm thấy mã số sổ tiết kiệm!")
            continue
        if found_acc["status"] == "closed":
            print("[LỖI] Không thể thao tác tính toán vì tài khoản sổ tiết kiệm đã tất toán!")
            continue
            
        actual_months_str = input("Nhập số tháng thực tế đã gửi: ").strip()
        
        # --- BẪY 7: Số tháng thực gửi không hợp lệ hoặc lớn hơn kỳ hạn ---
        if not actual_months_str.isdigit() or int(actual_months_str) <= 0:
            print("[LỖI] Số tháng thực gửi không hợp lệ!")
            continue
            
        actual_months = int(actual_months_str)
        if actual_months >= found_acc["term_months"]:
            print(f"[THÔNG BÁO] Số tháng thực gửi ({actual_months} tháng) đã đạt hoặc vượt kỳ hạn gốc ({found_acc['term_months']} tháng). Hệ thống khuyến khích rút theo diện ĐÚNG HẠN (Chức năng 5) để nhận đủ lãi suất {found_acc['interest_rate']}%!")
            continue
            
        # Tính lãi phạt trước hạn theo quy định: Lãi suất 0.5% / năm cố định
        penalty_rate = 0.5
        penalty_interest = (found_acc["balance"] * penalty_rate / 100 * actual_months) / 12
        total_receive = found_acc["balance"] + penalty_interest
        
        print(f"KẾT QUẢ PHẠT TẤT TOÁN TRƯỚC HẠN [{check_id}]:")
        print(f" - Lãi suất phạt áp dụng: {penalty_rate}%/năm (Diện rút trước hạn)")
        print(f" - Số tháng gửi thực tế : {actual_months} / {found_acc['term_months']} tháng")
        print(f" - Tiền lãi nhận thực tế: {penalty_interest:,} VNĐ")
        print(f" -> TỔNG TIỀN THU HỒI   : {total_receive:,} VNĐ")

    # =========================================================================
    # CHỨC NĂNG 7: THOÁT CHƯƠNG TRÌNH
    # =========================================================================
    elif choice == 7:
        print("\nThoát chương trình hệ thống.")
        print("🙏 Cảm ơn bạn đã sử dụng cổng giao dịch lõi TechBank. Hẹn gặp lại!")
        break