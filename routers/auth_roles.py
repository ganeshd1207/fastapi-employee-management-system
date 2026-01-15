from fastapi import Depends, HTTPException, status
from routers.auth_oauth2 import get_current_user
import database_model


# Only HR allowed for write actions (POST/DELETE)
def require_hr_user(current_user: database_model.User = Depends(get_current_user)):
    if current_user.roll != "HR":
        raise HTTPException(
            status_code=403,
            detail="Only HR users can perform this action"
        )
    return current_user

# Manager + HR allowed to view (GET)
def require_manager_or_hr(current_user: database_model.User = Depends(get_current_user)):
    if current_user.roll not in ["HR", "Manager"]:
        raise HTTPException(
            status_code=403,
            detail="Only Manager or HR can view employees"
        )
    return current_user
