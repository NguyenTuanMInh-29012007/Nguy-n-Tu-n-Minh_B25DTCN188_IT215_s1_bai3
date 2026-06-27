# Input của bài toán là gì? - id, name, status
# Output mong muốn là gì? - JSON chứa message và kèm theo danh sách 'data' có chứa trạng thái active
# Điều kiện nào dùng để xác định sinh viên đang học? - điều kiện : status == active
# Các bước xử lý API GET /students/active. 
    # 1.tạo 1 danh sách rỗng
    # 2.sau đó dùng for duyệt và điều kiện trạng thái là active và thêm vào danh sách rỗng đó
    # 3.sau đó hiển thị nếu có



from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")

def get_students():
    student_list = []
    for student in students:
        if student['status'] == 'active':
            student_list.append(student)
    
    if not students:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }

    return {
        "message": "Danh sách sinh viên đang học",
        "data": student_list
    }
