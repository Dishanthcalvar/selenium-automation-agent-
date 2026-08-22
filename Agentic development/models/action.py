"""Action model definitions.

This module defines the schema used between the planner and action executor.
Only validated structured actions should move forward to Selenium execution.
"""

from enum import Enum
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, HttpUrl


class ActionType(str, Enum):
	"""Supported agent actions for v1."""

	NAVIGATE = "navigate"
	CLICK = "click"
	TYPE = "type"
	SCROLL = "scroll"
	WAIT = "wait"
	BACK = "back"
	FORWARD = "forward"
	SELECT = "select"
	PRESS_KEY = "press_key"
	DONE = "done"


class ActionBase(BaseModel):
	"""Base schema shared by all actions."""

	model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

	action: ActionType


class NavigateAction(ActionBase):
	"""Navigate the current browser session to a specific URL."""

	action: Literal[ActionType.NAVIGATE]
	url: HttpUrl


class ClickAction(ActionBase):
	"""Click a target element identified from the latest observation."""

	action: Literal[ActionType.CLICK]
	target: str = Field(min_length=1)


class TypeAction(ActionBase):
	"""Type text into a target input element."""

	action: Literal[ActionType.TYPE]
	target: str = Field(min_length=1)
	text: str


class ScrollAction(ActionBase):
	"""Scroll the page in the given direction by a positive pixel amount."""

	action: Literal[ActionType.SCROLL]
	direction: Literal["up", "down"] = "down"
	amount: int = Field(default=600, gt=0)


class WaitAction(ActionBase):
	"""Pause execution for a short, explicit wait duration."""

	action: Literal[ActionType.WAIT]
	milliseconds: int = Field(default=1000, gt=0)


class BackAction(ActionBase):
	"""Navigate one step back in browser history."""

	action: Literal[ActionType.BACK]


class ForwardAction(ActionBase):
	"""Navigate one step forward in browser history."""

	action: Literal[ActionType.FORWARD]


class SelectAction(ActionBase):
	"""Choose a value from a select/dropdown target element."""

	action: Literal[ActionType.SELECT]
	target: str = Field(min_length=1)
	value: str = Field(min_length=1)


class PressKeyAction(ActionBase):
	"""Send a keyboard key input to the active context."""

	action: Literal[ActionType.PRESS_KEY]
	key: str = Field(min_length=1)


class DoneAction(ActionBase):
	"""Mark the task as completed and provide a completion reason."""

	action: Literal[ActionType.DONE]
	reason: str = Field(min_length=1)


AgentAction = (
	NavigateAction
	| ClickAction
	| TypeAction
	| ScrollAction
	| WaitAction
	| BackAction
	| ForwardAction
	| SelectAction
	| PressKeyAction
	| DoneAction
)
