from sqlmodel import SQLModel,Field
from datetime import date,datetime,timezone

class RoomBooking(SQLModel,table=True):
    __tablename__ = "roombooking"

    id : int | None = Field(default=None,primary_key=True)
    meeting_subject : str = Field(index=True,max_length=255,description="会议主题")
    applicant : str = Field(index=True,max_length=50,description="申请人")
    room_name : str = Field(index=True,max_length=100,description="会议室名称")
    booking_date : date = Field(description="预约日期")
    start_time : datetime = Field(description="开始时间")
    end_time : datetime = Field(description="结束时间")
    attendee_count : int = Field(description="参会人数")
    booking_status : int = Field(default=0,description="预约状态")
    create_time : datetime = Field(default_factory=lambda:datetime.now(timezone.utc))