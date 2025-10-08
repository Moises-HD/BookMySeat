import boto3, os
from app.config import settings


_s3 = boto3.client(
    "s3",
    endpoint_url=settings.s3_endpoint,
    aws_access_key_id=settings.s3_access_key,
    aws_secret_access_key=settings.s3_secret_key,
    region_name=settings.s3_region,
    )


def s3_put_bytes(key: str, data: bytes, content_type: str):
    _s3.put_object(Bucket=settings.s3_bucket, Key=key, Body=data, ContentType=content_type)


def s3_signed_url(key: str, expires=3600):
    return _s3.generate_presigned_url("get_object", Params={"Bucket": settings.s3_bucket, "Key": key}, ExpiresIn=expires)