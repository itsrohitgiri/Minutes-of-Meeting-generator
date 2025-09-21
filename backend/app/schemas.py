from pydantic import BaseModel
from typing import List, Optional

class ActionItem(BaseModel):
    item: str
    responsible: str
    deadline: Optional[str] = None

class MoMResponse(BaseModel):
    summary: str
    decisions: List[str]
    action_items: List[ActionItem]
    open_questions: List[str]
