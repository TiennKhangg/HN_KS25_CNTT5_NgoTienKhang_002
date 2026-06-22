class Student:
    def __init__(self, id, name, theory_score , practice_score , assignment_score):
        self.id = id
        self.name = name
        self.theory_score = theory_score
        self.practice_score = practice_score
        self.assignment_score = assignment_score
        self.average_score  = 0
        self.academic_type  = ""

        self.calculate_average()
        self.classify_academic()

    def calculate_average(self):
        final = self.theory_score * 0.4 + self.practice_score * 0.4 + self.assignment_score * 0.2
        self.average_score = final

    def classify_academic(self):
        if float(self.average_score) < 5.0:
            self.academic_type = "Yếu"
        elif float(self.average_score) < 6.5:
            self.academic_type = "Trung bình"
        elif float(self.average_score) < 8.0:
            self.academic_type = "Khá"
        else:
            self.academic_type = "Giỏi"
    
class StudentManager:
    def __init__(self):
        self.students = [Student("SV01", "Đoàn Minh Anh", 10, 9, 10 ),
                         Student("SV02", "Phạm Anh", 10, 9, 0 )]
        
    def add_student(self):
        check = True
        while True:
            new_id = input("Nhập mã sinh viên mới: ")
            if not new_id:
                print("Mã sinh viên không được rỗng ")
                continue
            for i in self.students:
                if i.id == new_id:
                    check = False
            if  check == False:
                print("Mã sinh viên không được trùng")
                continue
            else:
                break
        while True:
            new_name = input("Nhập họ tên sinh viên mới: ").strip().title()
            if not new_name:
                print("Tên sinh viên không được để rỗng!")
                continue
            break
        while True:
            try:
                new_theory_score = int(input(("Nhập điểm lý thuyết: ")))
                if new_theory_score < 0 or new_theory_score > 10:
                    print("Điểm lý thuyết phải là số từ 0 đến 10 ")
                    continue
                break
            except:
                print("Điểm thì phải nhập số")
        while True:
            try:
                new_practice_score  = int(input(("Nhập điểm thực hành: ")))
                if new_practice_score < 0 or new_practice_score > 10:
                    print("Điểm lý thuyết phải là số từ 0 đến 10 ")
                    continue
                break
            except:
                print("Điểm thì phải nhập số")
        while True:
            try:
                new_assignment_score  = int(input(("Nhập điểm bài tập: ")))
                if new_assignment_score < 0 or new_assignment_score > 10:
                    print("Điểm lý thuyết phải là số từ 0 đến 10 ")
                    continue
                break
            except:
                print("Điểm thì phải nhập số")
        new_student = Student(new_id,new_name,new_theory_score,new_practice_score,new_assignment_score)
        self.students.append(new_student)
        print("Thêm sinh viên thành công")
        
    def show_all(self):
        if not self.students:
            print("Danh sách sinh viên đang rỗng!")
            return
        else:
            print(f"{"Mã sinh viên":<20} | "
                  f"{"Họ tên":<20} | "
                  f"{"Điểm lý thuyết":<25} | "
                  f"{"Điểm thực hành":<25} | "
                  f"{"Điểm bài tập":<20} | "
                  f"{"Điểm tổng kết":<20} | "
                  f"{"Học lực":<20} | ")
            for i in self.students:
                print(  f"{i.id:<20} | "
                        f"{i.name:<20} | "
                        f"{i.theory_score:<25} | "
                        f"{i.practice_score:<25} | "
                        f"{i.assignment_score:<20} | "
                        f"{i.average_score:<20} | "
                        f"{i.academic_type:<20} | ")
                
    def update_student(self):
        search = input("Nhập mã sinh viên cần tìm: ").strip()
        for i, stundet in enumerate(self.students):
            if stundet.id == search:
                while True:
                    try:
                        new_theory_score = int(input(("Nhập điểm lý thuyết: ")))
                        if new_theory_score < 0 or new_theory_score > 10:
                            print("Điểm lý thuyết phải là số từ 0 đến 10 ")
                            continue
                        break
                    except:
                        print("Điểm thì phải nhập số")
                while True:
                    try:
                        new_practice_score  = int(input(("Nhập điểm thực hành: ")))
                        if new_practice_score < 0 or new_practice_score > 10:
                            print("Điểm lý thuyết phải là số từ 0 đến 10 ")
                            continue
                        break
                    except:
                        print("Điểm thì phải nhập số")
                while True:
                    try:
                        new_assignment_score  = int(input(("Nhập điểm bài tập: ")))
                        if new_assignment_score < 0 or new_assignment_score > 10:
                            print("Điểm lý thuyết phải là số từ 0 đến 10 ")
                            continue
                        break
                    except:
                        print("Điểm thì phải nhập số")
                self.students[i].theory_score = new_theory_score 
                self.students[i].practice_score = new_practice_score
                self.students[i].assignment_score = new_assignment_score
                self.students[i].calculate_average()
                self.students[i].classify_academic()
                print("Cập nhật thành công")
                return
        print("Không tìm thấy sinh viên")
            
    def delete_student(self):
        flag = False
        search = input("Nhập mã sinh viên cần xóa: ").strip()
        for i, stundet in enumerate(self.students):
            if stundet.id == search:
                flag = True
        if flag == True:
            while True:
                check = input("Xác nhận xóa(Y/N): ").strip().upper()
                if check == "Y": 
                    self.students.pop(i)
                    print("Đã xóa thành công sinh viên")
                    return
                elif check == "N":
                    print("Hủy thao tác xóa")
                    return
                else:
                    print("Lựa chọn không hợp lệ")
                    continue
        print("Không tìm thấy sinh viên")  

    def search_student(self):
        find = False
        index = -1
        search = input("Nhập tên sinh viên cần Tìm: ").strip()
        for i, stundet in enumerate(self.students):
            if  search in stundet.name:
                find = True
                index = i
            if find == True:
                print(  f"{self.students[index].id:<20} | "
                            f"{self.students[index].name:<20} | "
                            f"{self.students[index].theory_score:<25} | "
                            f"{self.students[index].practice_score:<25} | "
                            f"{self.students[index].assignment_score:<20} | "
                            f"{self.students[index].average_score:<20} | "
                            f"{self.students[index].academic_type:<20} | ")
        if not find: print("Không tìm thấy sinh viên")

    def statistics(self):
        pass

def show_menu():
    print("""
================ MENU ================
1. Hiển thị danh sách sinh viên
2. Thêm sinh viên mới
3. Cập nhật điểm sinh viên
4. Xóa sinh viên
5. Tìm kiếm sinh viên
6. Thoát
=====================================

""")
def main():
    manager = StudentManager()
    while True:
        show_menu()
        try:
            choose = int(input("Nhập lựa chọn: "))
            match choose:
                case 1:
                    manager.show_all()
                case 2:
                    manager.add_student()
                case 3:
                    manager.update_student()
                case 4:
                    manager.delete_student()
                case 5:
                    manager.search_student()
                case 6:
                    print("Cảm ơn bạn đã sử dụng hệ thống quản lý sinh viên!")
                    break
                    
        except:
            print("Lựa chọn chỉ nhận từ (1-6)")

main()