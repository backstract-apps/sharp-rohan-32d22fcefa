from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TranscriptionJobs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    file_name: Optional[str]=None
    status: Optional[str]=None
    progress_percent: Optional[Union[int, float]]=None
    error_message: Optional[str]=None
    created_at_dt: Optional[Any]=None
    completed_at_dt: Optional[Any]=None


class ReadTranscriptionJobs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    file_name: Optional[str]=None
    status: Optional[str]=None
    progress_percent: Optional[Union[int, float]]=None
    error_message: Optional[str]=None
    created_at_dt: Optional[Any]=None
    completed_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Transcripts(BaseModel):
    job_id: Optional[Union[int, float]]=None
    full_text: Optional[str]=None
    segments_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTranscripts(BaseModel):
    job_id: Optional[Union[int, float]]=None
    full_text: Optional[str]=None
    segments_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Summaries(BaseModel):
    job_id: Optional[Union[int, float]]=None
    overview_text: Optional[str]=None
    key_points_json: Optional[str]=None
    detected_topics_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSummaries(BaseModel):
    job_id: Optional[Union[int, float]]=None
    overview_text: Optional[str]=None
    key_points_json: Optional[str]=None
    detected_topics_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTranscripts(BaseModel):
    job_id: Optional[Union[int, float]]=None
    full_text: Optional[str]=None
    segments_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTranscriptsId(BaseModel):
    id: Union[int, float] = Field(...)
    job_id: Optional[Union[int, float]]=None
    full_text: Optional[str]=None
    segments_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSummaries(BaseModel):
    job_id: Optional[Union[int, float]]=None
    overview_text: Optional[str]=None
    key_points_json: Optional[str]=None
    detected_topics_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSummariesId(BaseModel):
    id: Union[int, float] = Field(...)
    job_id: Optional[Union[int, float]]=None
    overview_text: Optional[str]=None
    key_points_json: Optional[str]=None
    detected_topics_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTranscriptionJobs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    file_name: Optional[str]=None
    status: Optional[str]=None
    progress_percent: Optional[Union[int, float]]=None
    error_message: Optional[str]=None
    created_at_dt: Optional[str]=None
    completed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTranscriptionJobsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    file_name: Optional[str]=None
    status: Optional[str]=None
    progress_percent: Optional[Union[int, float]]=None
    error_message: Optional[str]=None
    created_at_dt: Optional[str]=None
    completed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTranscriptsIdQueryParams(BaseModel):
    """Query parameter validation for get_transcripts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSummariesIdQueryParams(BaseModel):
    """Query parameter validation for get_summaries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTranscriptionJobsIdQueryParams(BaseModel):
    """Query parameter validation for get_transcription_jobs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTranscriptionJobsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transcription_jobs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTranscriptsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transcripts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSummariesIdQueryParams(BaseModel):
    """Query parameter validation for delete_summaries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
