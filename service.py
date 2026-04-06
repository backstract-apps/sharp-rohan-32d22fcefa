from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_transcripts(request: Request, db: Session):

    query = db.query(models.Transcripts)

    transcripts_all = query.all()
    transcripts_all = (
        [new_data.to_dict() for new_data in transcripts_all]
        if transcripts_all
        else transcripts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcripts_all": transcripts_all},
    }
    return res


async def get_transcripts_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transcripts)
    query = query.filter(and_(models.Transcripts.id == id))

    transcripts_one = query.first()

    transcripts_one = (
        (
            transcripts_one.to_dict()
            if hasattr(transcripts_one, "to_dict")
            else vars(transcripts_one)
        )
        if transcripts_one
        else transcripts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcripts_one": transcripts_one},
    }
    return res


async def post_transcripts(
    request: Request,
    db: Session,
    raw_data: schemas.PostTranscripts,
):
    job_id: Union[int, float] = raw_data.job_id
    full_text: str = raw_data.full_text
    segments_json: str = raw_data.segments_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "job_id": job_id,
        "full_text": full_text,
        "created_at_dt": created_at_dt,
        "segments_json": segments_json,
    }
    new_transcripts = models.Transcripts(**record_to_be_added)
    db.add(new_transcripts)
    db.commit()
    db.refresh(new_transcripts)
    transcripts_inserted_record = new_transcripts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcripts_inserted_record": transcripts_inserted_record},
    }
    return res


async def put_transcripts_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTranscriptsId,
):
    id: Union[int, float] = raw_data.id
    job_id: Union[int, float] = raw_data.job_id
    full_text: str = raw_data.full_text
    segments_json: str = raw_data.segments_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Transcripts)
    query = query.filter(and_(models.Transcripts.id == id))
    transcripts_edited_record = query.first()

    if transcripts_edited_record:
        for key, value in {
            "id": id,
            "job_id": job_id,
            "full_text": full_text,
            "created_at_dt": created_at_dt,
            "segments_json": segments_json,
        }.items():
            setattr(transcripts_edited_record, key, value)

        db.commit()

        db.refresh(transcripts_edited_record)

        transcripts_edited_record = (
            transcripts_edited_record.to_dict()
            if hasattr(transcripts_edited_record, "to_dict")
            else vars(transcripts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcripts_edited_record": transcripts_edited_record},
    }
    return res


async def get_summaries(request: Request, db: Session):

    query = db.query(models.Summaries)

    summaries_all = query.all()
    summaries_all = (
        [new_data.to_dict() for new_data in summaries_all]
        if summaries_all
        else summaries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"summaries_all": summaries_all},
    }
    return res


async def get_summaries_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Summaries)
    query = query.filter(and_(models.Summaries.id == id))

    summaries_one = query.first()

    summaries_one = (
        (
            summaries_one.to_dict()
            if hasattr(summaries_one, "to_dict")
            else vars(summaries_one)
        )
        if summaries_one
        else summaries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"summaries_one": summaries_one},
    }
    return res


async def post_summaries(
    request: Request,
    db: Session,
    raw_data: schemas.PostSummaries,
):
    job_id: Union[int, float] = raw_data.job_id
    overview_text: str = raw_data.overview_text
    key_points_json: str = raw_data.key_points_json
    detected_topics_json: str = raw_data.detected_topics_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "job_id": job_id,
        "created_at_dt": created_at_dt,
        "overview_text": overview_text,
        "key_points_json": key_points_json,
        "detected_topics_json": detected_topics_json,
    }
    new_summaries = models.Summaries(**record_to_be_added)
    db.add(new_summaries)
    db.commit()
    db.refresh(new_summaries)
    summaries_inserted_record = new_summaries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"summaries_inserted_record": summaries_inserted_record},
    }
    return res


async def put_summaries_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSummariesId,
):
    id: Union[int, float] = raw_data.id
    job_id: Union[int, float] = raw_data.job_id
    overview_text: str = raw_data.overview_text
    key_points_json: str = raw_data.key_points_json
    detected_topics_json: str = raw_data.detected_topics_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Summaries)
    query = query.filter(and_(models.Summaries.id == id))
    summaries_edited_record = query.first()

    if summaries_edited_record:
        for key, value in {
            "id": id,
            "job_id": job_id,
            "created_at_dt": created_at_dt,
            "overview_text": overview_text,
            "key_points_json": key_points_json,
            "detected_topics_json": detected_topics_json,
        }.items():
            setattr(summaries_edited_record, key, value)

        db.commit()

        db.refresh(summaries_edited_record)

        summaries_edited_record = (
            summaries_edited_record.to_dict()
            if hasattr(summaries_edited_record, "to_dict")
            else vars(summaries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"summaries_edited_record": summaries_edited_record},
    }
    return res


async def get_transcription_jobs(request: Request, db: Session):

    query = db.query(models.TranscriptionJobs)

    transcription_jobs_all = query.all()
    transcription_jobs_all = (
        [new_data.to_dict() for new_data in transcription_jobs_all]
        if transcription_jobs_all
        else transcription_jobs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcription_jobs_all": transcription_jobs_all},
    }
    return res


async def get_transcription_jobs_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.TranscriptionJobs)
    query = query.filter(and_(models.TranscriptionJobs.id == id))

    transcription_jobs_one = query.first()

    transcription_jobs_one = (
        (
            transcription_jobs_one.to_dict()
            if hasattr(transcription_jobs_one, "to_dict")
            else vars(transcription_jobs_one)
        )
        if transcription_jobs_one
        else transcription_jobs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcription_jobs_one": transcription_jobs_one},
    }
    return res


async def post_transcription_jobs(
    request: Request,
    db: Session,
    raw_data: schemas.PostTranscriptionJobs,
):
    user_id: Union[int, float] = raw_data.user_id
    file_name: str = raw_data.file_name
    status: str = raw_data.status
    progress_percent: Union[int, float] = raw_data.progress_percent
    error_message: str = raw_data.error_message
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    completed_at_dt: str = convert_to_datetime(raw_data.completed_at_dt)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "file_name": file_name,
        "created_at_dt": created_at_dt,
        "error_message": error_message,
        "completed_at_dt": completed_at_dt,
        "progress_percent": progress_percent,
    }
    new_transcription_jobs = models.TranscriptionJobs(**record_to_be_added)
    db.add(new_transcription_jobs)
    db.commit()
    db.refresh(new_transcription_jobs)
    transcription_jobs_inserted_record = new_transcription_jobs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "transcription_jobs_inserted_record": transcription_jobs_inserted_record
        },
    }
    return res


async def put_transcription_jobs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTranscriptionJobsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    file_name: str = raw_data.file_name
    status: str = raw_data.status
    progress_percent: Union[int, float] = raw_data.progress_percent
    error_message: str = raw_data.error_message
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    completed_at_dt: str = convert_to_datetime(raw_data.completed_at_dt)

    query = db.query(models.TranscriptionJobs)
    query = query.filter(and_(models.TranscriptionJobs.id == id))
    transcription_jobs_edited_record = query.first()

    if transcription_jobs_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "file_name": file_name,
            "created_at_dt": created_at_dt,
            "error_message": error_message,
            "completed_at_dt": completed_at_dt,
            "progress_percent": progress_percent,
        }.items():
            setattr(transcription_jobs_edited_record, key, value)

        db.commit()

        db.refresh(transcription_jobs_edited_record)

        transcription_jobs_edited_record = (
            transcription_jobs_edited_record.to_dict()
            if hasattr(transcription_jobs_edited_record, "to_dict")
            else vars(transcription_jobs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcription_jobs_edited_record": transcription_jobs_edited_record},
    }
    return res


async def delete_transcription_jobs_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.TranscriptionJobs)
    query = query.filter(and_(models.TranscriptionJobs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transcription_jobs_deleted = record_to_delete.to_dict()
    else:
        transcription_jobs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcription_jobs_deleted": transcription_jobs_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_transcripts_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transcripts)
    query = query.filter(and_(models.Transcripts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transcripts_deleted = record_to_delete.to_dict()
    else:
        transcripts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcripts_deleted": transcripts_deleted},
    }
    return res


async def delete_summaries_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Summaries)
    query = query.filter(and_(models.Summaries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        summaries_deleted = record_to_delete.to_dict()
    else:
        summaries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"summaries_deleted": summaries_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJheXVzaC5zb3RpQG1heXNvbi5kZXYiLCAidXNlcl9pZCI6ICJhMWE5YmEwMzcwZTA0ZmM5OTg0YzRlYzYxMzljYWIxMCIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTEyIiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIxIiwgInVzZXJfbmFtZSI6ICJheXVzaC5zb3RpIiwgInNpZ251cF9xdWVzdGlvbiI6IDAsICJ0b2tlbl9saW1pdCI6IG51bGwsICJ0b2tlbl90eXBlIjogImFjY2VzcyIsICJleHAiOiAxNzc2MTE0OTI4LCAiZXhwaXJ5X3RpbWUiOiAxNzc2MTE0OTI4fZVP53ZEvwEYllSC2ksvlqK0UQFmCtGHQuOnJFz2fbwlxCD69WAdSJpVuLdPZBSwjkhcYFHSsuJPidqCiYVCuwo",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://api.beemerbenzbentley.site/sigma/api/v1/sso/auth/google/login?collection_id=coll_5b83bb26fa344ee29bcaba721f2db806",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    record_to_be_added = {"email": user_identity, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """HEJsz_yTUepykD4UpPlpy5Nm7Y-jf1ubVSvj9eDeBEs="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """HEJsz_yTUepykD4UpPlpy5Nm7Y-jf1ubVSvj9eDeBEs=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": user_profile},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """HEJsz_yTUepykD4UpPlpy5Nm7Y-jf1ubVSvj9eDeBEs="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res
