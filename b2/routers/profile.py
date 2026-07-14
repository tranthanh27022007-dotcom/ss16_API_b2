from fastapi import APIRouter, HTTPException, status

from models import users, profiles
from schemas import UserProfileCreate

router = APIRouter(tags=["Profiles"])


@router.get("/users")
def get_users():
    return users


@router.get("/profiles")
def get_profiles():
    return profiles


@router.post(
    "/users/{user_id}/profile",
    status_code=status.HTTP_201_CREATED
)
def create_profile(
    user_id: int,
    profile_data: UserProfileCreate
):

    # Kiểm tra người dùng tồn tại
    existing_user = next(
        (
            user
            for user in users
            if user["id"] == user_id
        ),
        None
    )

    if existing_user is None:
        raise HTTPException(
            status_code=404,
            detail="Người dùng không tồn tại"
        )

    # Kiểm tra người dùng đã có hồ sơ
    existing_profile = next(
        (
            profile
            for profile in profiles
            if profile["user_id"] == user_id
        ),
        None
    )

    if existing_profile:
        raise HTTPException(
            status_code=409,
            detail="Người dùng đã có hồ sơ"
        )

    # Kiểm tra trùng số điện thoại
    duplicated_phone = next(
        (
            profile
            for profile in profiles
            if profile["phone"] == profile_data.phone
        ),
        None
    )

    if duplicated_phone:
        raise HTTPException(
            status_code=409,
            detail="Số điện thoại đã được sử dụng"
        )

    new_profile = {
        "id": len(profiles) + 1,
        "full_name": profile_data.full_name,
        "phone": profile_data.phone,
        "address": profile_data.address,
        "user_id": user_id
    }

    profiles.append(new_profile)

    return new_profile