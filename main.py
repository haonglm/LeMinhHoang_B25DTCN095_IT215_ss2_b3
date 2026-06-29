from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_student():
    list = []

    for student in students:
        if student["status"] == "active":
            list.append(student)
    
    if len(list) == 0:
        return {
            "message": "Không có sinh viên nào đang học",
            "data": []
            }
    
    return {
        "message": "Danh sách sinh viên có trạng thái hoạt động",
        "data": list
        }