from fastapi import FastAPI

app = FastAPI()

# Bước 1: Client gửi yêu cầu GET /students
@app.get("/students")
def get_students():

    # Bước 2: FastAPI gọi hàm get_students().

    # Bước 3: Trả về danh sách sinh viên.
    return {
        "message": "Danh sách sinh viên"
    }


# Bước 1: Client gửi yêu cầu GET /students/detail
@app.get("/students/detail")
def get_student_detail():

    # Bước 2: Trả về thông tin chi tiết sinh viên.
    return {
        "message": "Thông tin chi tiết sinh viên"
    }


# Bước 1: Client gửi yêu cầu POST /students
@app.post("/students")
def create_student():

    # Bước 2: Thực hiện thêm sinh viên mới.
    return {
        "message": "Thêm sinh viên thành công"
    }


# Bước 1: Client gửi yêu cầu PUT /students/update
@app.put("/students/update")
def update_student():

    # Bước 2: Thực hiện cập nhật thông tin sinh viên.
    return {
        "message": "Cập nhật sinh viên thành công"
    }


# Bước 1: Client gửi yêu cầu DELETE /students/delete
@app.delete("/students/delete")
def delete_student():

    # Bước 2: Thực hiện xóa sinh viên.
    return {
        "message": "Xóa sinh viên thành công"
    }


# Bước 1: Client gửi yêu cầu GET /students/statistics
@app.get("/students/statistics")
def student_statistics():

    # Bước 2: Trả về thống kê sinh viên.
    return {
        "message": "Thống kê sinh viên"
    }


# Endpoint mở rộng 1
# Bước 1: Client gửi yêu cầu GET /students/active
@app.get("/students/active")
def get_active_students():

    # Bước 2: Trả về danh sách sinh viên đang học.
    return {
        "message": "Danh sách sinh viên đang học"
    }


# Endpoint mở rộng 2
# Bước 1: Client gửi yêu cầu GET /students/top
@app.get("/students/top")
def get_top_students():

    # Bước 2: Trả về danh sách sinh viên tiêu biểu.
    return {
        "message": "Danh sách sinh viên tiêu biểu"
    }