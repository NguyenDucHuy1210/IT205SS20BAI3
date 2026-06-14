import logging

logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
)

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]


def display_matches(match_list):
    """
    Hiển thị danh sách trận đấu.

    Args:
        match_list (list): Danh sách trận đấu.

    Returns:
        None
    """
    logging.info("User viewed the match list.")

    if len(match_list) == 0:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(
        f"{'Mã trận':<10}|{'Đội A':<17}|{'Đội B':<17}|{'Tỷ số':<8}|{'Trạng thái'}"
    )
    print("-" * 70)

    for match in match_list:
        try:
            score = f"{match['score_a']}-{match['score_b']}"
        except KeyError as error:
            logging.error(f"Missing key: {error}")
            score = "N/A"

        print(
            f"{match['match_id']:<10}|"
            f"{match['team_a']:<17}|"
            f"{match['team_b']:<17}|"
            f"{score:<8}|"
            f"{match['status']}"
        )


def add_match(match_list):
    """
    Thêm trận đấu mới.

    Args:
        match_list (list): Danh sách trận đấu.

    Returns:
        None
    """
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = input("Nhập mã trận đấu: ").strip()

    if match_id == "":
        print("Mã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return

    for match in match_list:
        if match["match_id"] == match_id:
            print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
            logging.warning(f"Match ID {match_id} already exists.")
            return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if team_a == "" or team_b == "":
        print("Tên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return

    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }

    match_list.append(new_match)

    print(f"Thành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")


def input_score(team_name):
    """
    Nhập điểm hợp lệ.

    Args:
        team_name (str): Tên đội.

    Returns:
        int
    """
    while True:
        try:
            score = int(input(f"Nhập điểm {team_name}: "))

            if score < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score}")
                continue

            return score

        except ValueError as error:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {error}")


def update_score(match_list):
    """
    Cập nhật tỷ số trận đấu.

    Args:
        match_list (list): Danh sách trận đấu.

    Returns:
        None
    """
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")

    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()

    target_match = None

    for match in match_list:
        if match["match_id"] == match_id:
            target_match = match
            break

    if target_match is None:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(
            f"User tried to update non-existing match {match_id}"
        )
        return

    print(
        f"\nTrận đấu: "
        f"{target_match['team_a']} vs {target_match['team_b']} "
        f"({target_match['status']})"
    )

    score_a = input_score("Đội A")
    score_b = input_score("Đội B")

    status = "Completed"

    if score_a == 0 and score_b == 0:
        confirm = input(
            "Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): "
        ).lower()

        if confirm == "y":
            status = "Completed"
        else:
            status = "Pending"

    target_match["score_a"] = score_a
    target_match["score_b"] = score_b
    target_match["status"] = status

    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")


def determine_winner(match):
    """
    Xác định đội thắng.

    Args:
        match (dict): Thông tin trận đấu.

    Returns:
        str
    """
    if match["status"] == "Pending":
        return "Not Started"

    try:
        score_a = match["score_a"]
        score_b = match["score_b"]
    except KeyError:
        return "Unknown"

    if score_a > score_b:
        return match["team_a"]

    if score_b > score_a:
        return match["team_b"]

    return "Draw"


def generate_report(match_list):
    """
    Sinh báo cáo thống kê.

    Args:
        match_list (list): Danh sách trận đấu.

    Returns:
        None
    """
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")

    completed_count = 0

    for match in match_list:
        if match["status"] == "Completed":
            completed_count += 1

            try:
                print(
                    f"{match['match_id']}: "
                    f"{match['team_a']} "
                    f"{match['score_a']}-"
                    f"{match['score_b']} "
                    f"{match['team_b']} | "
                    f"Kết quả: {determine_winner(match)}"
                )
            except KeyError as error:
                logging.error(f"Missing key: {error}")

    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")

    print(f"\nTổng số trận đã hoàn thành: {completed_count}")

    logging.info("User generated tournament report.")


def main():
    """Hàm chính của chương trình."""
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")
        print("==================================================")

        try:
            choice = int(input("Chọn chức năng (1-5): "))

            match choice:
                case 1:
                    display_matches(matches)
                case 2:
                    add_match(matches)
                case 3:
                    update_score(matches)
                case 4:
                    generate_report(matches)
                case 5:
                    logging.info("Tournament system closed.")
                    print("Đã thoát chương trình.")
                    break
                case _:
                    print("Lựa chọn không hợp lệ.")
                    logging.warning("Invalid menu choice selected")

        except ValueError as error:
            print("Vui lòng nhập số từ 1 đến 5.")
            logging.error(f"Invalid menu input. Error: {error}")


if __name__ == "__main__":
    main()