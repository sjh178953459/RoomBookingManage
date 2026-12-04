from pydantic import BaseModel,Field
from datetime import date,datetime

# 定义响应式约束
class RoomBookingRead(BaseModel):
    id : int | None
    meeting_subject : str
    applicant : str
    room_name : str
    booking_date : date
    start_time : datetime
    end_time : datetime
    attendee_count : int
    booking_status : int
    create_time : datetime


# 定义新增模型
class RoomBookingCreate(BaseModel):
    meeting_subject : str = Field(...,min_length=1,max_length=255,description="会议主题")
    applicant : str = Field(...,min_length=1,max_length=50,description="申请人")
    room_name : str = Field(...,min_length=1,max_length=100,description="会议室名称")
    booking_date : date = Field(...,description="预约日期")
    start_time : datetime = Field(...,description="开始时间")
    end_time : datetime = Field(...,description="结束时间")
    attendee_count : int = Field(...,ge=1,le=999,description="参会人数")
    booking_status : int = Field(default=0,ge=0,le=2,description="预约状态")

# 定义更新模型
class RoomBookingUpdate(BaseModel):
    meeting_subject : str | None = Field(None,min_length=1,max_length=255,description="会议主题")
    applicant : str | None = Field(None,min_length=1,max_length=50,description="申请人")
    room_name : str | None = Field(None,min_length=1,max_length=100,description="会议室名称")
    booking_date : date | None = Field(None,description="预约日期")
    start_time : datetime | None = Field(None,description="开始时间")
    end_time : datetime | None = Field(None,description="结束时间")
    attendee_count : int | None = Field(None,ge=1,le=999,description="参会人数")
    booking_status : int | None = Field(default=None,ge=0,le=2,description="预约状态")