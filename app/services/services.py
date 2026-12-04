from sqlmodel import Session,select
from sqlalchemy import func
from fastapi import HTTPException
from app.models.roombooking import RoomBooking
from app.schemas.roombooking import RoomBookingCreate,RoomBookingUpdate

class RoomBookingService:
    def __init__(self,db:Session):
        self.db = db

    # 获取列表
    def get_roombooking_list(
            self,
            page : int,
            offset : int,
            limit : int
    ) -> dict:
        base_query = select(RoomBooking)
        total = self.db.exec(select(func.count()).select_from(base_query.subquery())).one()
        rows = self.db.exec(base_query.offset(offset).limit(limit)).all()
        return {
            "total" : total,
            "page" : page,
            "items" : rows
        }

    # 详情列表
    def get_roombooking_read(
            self,
            roombooking_id : int
    ):
        roombooking = self.db.get(RoomBooking,roombooking_id)
        if not roombooking:
            raise HTTPException(status_code=404,detail="信息不存在")
        return roombooking

    # 新增
    def add_roombooking(
            self,
            roombooking_in : RoomBookingCreate
    ):
        db_roombooking = RoomBooking(**roombooking_in.model_dump())
        self.db.add(db_roombooking)
        self.db.commit()
        self.db.refresh(db_roombooking)
        return db_roombooking

    # 删除
    def delete_roombooking(
            self,
            roombooking_id : int
    ):
        roombooking = self.db.get(RoomBooking,roombooking_id)
        if not roombooking:
            raise HTTPException(status_code=404,detail="信息不存在")
        self.db.delete(roombooking)
        self.db.commit()
        return {
            "code" : 200,
            "message" : "删除成功"
        }

    # 更新
    def update_roombooking(
            self,
            roombooking_id : int,
            roombooking_in : RoomBookingUpdate
    ):
        roombooking = self.db.get(RoomBooking,roombooking_id)
        if not roombooking:
            raise HTTPException(status_code=404,detail="信息不存在")
        for key,value in roombooking_in.model_dump().items():
            setattr(roombooking,key,value)
        self.db.add(roombooking)
        self.db.commit()
        self.db.refresh(roombooking)
        return roombooking