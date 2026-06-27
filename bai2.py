from fastapi import FastAPI

app = FastAPI()

# Giả định danh sách sinh viên hiện có trong hệ thống
students = [
    {"id": 1, "name": "Nguyen Van A", "age": 20},
    {"id": 2, "name": "Tran Thi B", "age": 21},
    {"id": 3, "name": "Le Van C", "age": 19}
]

# Sửa endpoint thành /students và đổi tên hàm thành get_all_students


@app.get("/students")
def get_all_students():
    # Trả về toàn bộ danh sách sinh viên thay vì chỉ trả về students[0]
    return students
