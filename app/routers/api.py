from fastapi import APIRouter,HTTPException,status,Depends
from sqlmodel import Session,select
from pydantic import BaseModel

from app.utils.pageination import pageination
from app.schemas.roombooking import RoomBookingUpdate,RoomBookingCreate,RoomBookingRead
from app.database import get_db
from app.services.services import RoomBookingService

# 创建实例
router = APIRouter(
    prefix= "/roombooking",
    tags=["会议室预约"]
)

# 类型约束
class RoomBookingResponse(BaseModel):
    page : int
    total : int
    items : list[RoomBookingRead]

# 获取列表
@router.get("/",response_model=RoomBookingResponse)
def list_roombooking(
    page_in : dict = Depends(pageination),
    db:Session = Depends(get_db)
):
    services = RoomBookingService(db)
    return services.get_roombooking_list(
        page = page_in["page"],
        offset = page_in["offset"],
        limit = page_in["limit"]
    )

# 详情列表
@router.get("/{roombooking_id}",response_model=RoomBookingRead)
def read_roombooking(
    roombooking_id : int,
    db:Session =Depends(get_db)
):
    services = RoomBookingService(db)
    return services.get_roombooking_read(roombooking_id)

# 新增
@router.post("/",response_model=RoomBookingRead,status_code=status.HTTP_201_CREATED)
def create_roombooking(
    roombooking_in : RoomBookingCreate,
    db:Session = Depends(get_db)
):
    servies = RoomBookingService(db)
    return servies.add_roombooking(roombooking_in)

# 删除
@router.delete("/{roombooking_id}")
def delete_roombooking(
    roombooking_id : int,
    db:Session = Depends(get_db)
):
    services = RoomBookingService(db)
    return services.delete_roombooking(roombooking_id)

# 更新
@router.put("/{roombooking_id}")
def update_roombooking(
    roombooking_id : int,
    roombooking_in : RoomBookingUpdate,
    db : Session =Depends(get_db)
):
    services = RoomBookingService(db)
    return services.update_roombooking(
        roombooking_id,roombooking_in
    )
