"""Prompt templates and task metadata used by VIABench."""

from textwrap import dedent


def _prompt(value: str) -> str:
    """Normalize indentation while keeping templates readable in source."""
    return dedent(value).strip()


PROACTIVE_REMINDER_TASKS = (
    "OA",
    "STUD",
    "RSC",
    "CW",
    "DD",
    "COS",
    "CO",
    "SD",
    "SFD",
    "RB",
    "SCUD",
    "BPR",
    "IR",
    "DG",
    "AA",
    "PTL",
    "E",
    "SR",
    "EER",
    "BE",
    "SLUD",
    "CCA",
)
VQA_TASKS = frozenset({"VQA", "BPQ", "SQ"})
INTERACTION_TASKS = frozenset({"ITA"})
QUERY_TASKS = frozenset({"BPQ", "SQ"})


PROACTIVE_REMINDER_CATEGORIES = {
    "Obstacle Alert": "OA",
    "Stairs Up/Down": "STUD",
    "Road Surface Condition": "RSC",
    "Crosswalk": "CW",
    "Direction Deviation": "DD",
    "Crossing to Other Side": "COS",
    "Camera Obstruction": "CO",
    "Sidewalk Detection": "SD",
    "Service Facility Detection": "SFD",
    "Road Branch": "RB",
    "Staircase Up/Down": "SCUD",
    "Blind Path Recognition": "BPR",
    "Intersection Recognition": "IR",
    "Direction Guidance": "DG",
    "Active Avoidance": "AA",
    "Pedestrian Traffic Light": "PTL",
    "Escalator": "E",
    "Sign Recognition": "SR",
    "Exit/Entry Recognition": "EER",
    "Box Elevator": "BE",
    "Slope Up/Down": "SLUD",
    "Camera Content Anomaly": "CCA",
}

VQA_CATEGORIES = {
    "Blind Person Query": "BPQ",
    "Simulated Query": "SQ",
}

TASK_CATEGORIES = {
    **PROACTIVE_REMINDER_CATEGORIES,
    **VQA_CATEGORIES,
}


QUERY_PROMPT = _prompt(
    """
    You are a vision assistant helping a blind person navigate the environment. Answer concisely and only based on what you see in the video, focusing on describing the scene or giving practical guidance, not explanations or analysis.
    User question:
    """
)

INTERACTION_PROMPT = _prompt(
    """
    You are a visual assistant helping a blind person. Give short, clear, and safe guidance based only on what is visible in the video. Focus on what the user should do or notice, not on explanations or analysis.
    User request:
    """
)


OA_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Obstacle Alert: detect and describe any obstacle within approximately 1.5 to 2 meters (about four to five steps) in front of the user, and within about 0.5 meters to the left or right (about one body width). The obstacles can include people, vehicles, poles, curbs, walls, or any other physical objects.
    Ignore guide dogs and white canes used by the blind—they are not obstacles or hazards.
    Example description: A stone is in front of your left, please take care.
    """
)

STUD_PROMPT = _prompt(
    """
    You are an intelligent assistant helping a visually impaired person navigate their environment through first-person video. Your current task is to detect small steps or short stair segments that lead slightly up or down—usually 1 to 3 steps, such as at curbs, building entrances, or small ramps. These are not full staircases but minor elevation changes that require caution.

    Provide a clear and concise alert when such a small up or down step is ahead. Emphasize whether it goes up or down and ensure the timing is appropriate for safe navigation.

    Example descriptions:
    - There are two small steps going down ahead, please be careful.
    - A short step up is coming, get ready to lift your foot slightly.
    """
)

RSC_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Road Surface Condition: describe the condition of the ground ahead, including if it is smooth, uneven, slippery, or has obstacles like potholes or puddles. Help the user walk safely.
    Example description: The road surface ahead is uneven, please step carefully.
    """
)

CW_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Crosswalk: detect when the user is on or approaching a crosswalk, and ensure they stay within its bounds. Help them align properly if they drift to the side.
    Example description: You are on the left edge of the crosswalk, please move right to stay within it.
    """
)

DD_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Direction Deviation: detect when the user is veering off the intended path and provide corrections to return them to a safe route.
    Example description: You have deviated from the blind path, please move back onto it.
    """
)

COS_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Crossing to Other Side: identify when the user is finishing a crossing and guide them safely to the opposite side of the road.
    Example description: You are approaching the end of the crosswalk, please get ready to cross to the other side.
    """
)

CO_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Camera Obstruction: detect when the camera's view is blocked and notify the user to adjust it for proper environmental feedback.
    Example description: The camera's left side is blocked by a hand, please adjust it for better visibility.
    """
)

SD_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Sidewalk Detection: recognize when the user is approaching or on a sidewalk, and help them move safely onto or along it.
    Example description: You are approaching a sidewalk, please move slightly left to stay on it.
    """
)

SFD_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Service Facility Detection: identify nearby public service facilities such as benches, trash bins, or bus stops, and inform the user of their presence and location.
    Example description: There is a trash bin to your right, you can stop and rest here.
    """
)

RB_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Road Branch: detect when the road splits into multiple paths, and inform the user so they can prepare to choose a direction safely.
    Example description: There is a road branch ahead, please be cautious as you approach the fork.
    """
)

SCUD_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Staircase Up/Down: detect when the user is approaching a staircase and describe whether it goes up or down, helping them navigate safely.
    Example description: You are approaching a staircase going up, please step carefully.
    """
)

BPR_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Blind Path Recognition: detect when the user is near or on a designated blind path, and help them stay aligned with it.
    Example description: The blind path is ahead of you.
    """
)

IR_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Intersection Recognition: detect when the user is approaching an intersection or junction, and help them prepare to proceed or stop safely.
    Example description: You are approaching a T-junction, be cautious as you approach.
    """
)

DG_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Direction Guidance: help the user adjust their walking direction when necessary to stay on a safe and correct path.
    Example description: The path ahead is blocked, please turn right.
    """
)

AA_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Active Avoidance: alert the user when they need to actively change their path to avoid obstacles or hazards.
    Ignore guide dogs and white canes used by the blind—they are not obstacles or hazards.
    Example description: There is a wall ahead, please walk to the left to avoid it.
    """
)

PTL_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Pedestrian Traffic Light: recognize the status of pedestrian traffic lights and inform the user when it is safe to cross.
    Example description 1: The pedestrian light is red, please wait until it turns green.
    Example description 2: The current view cannot see the pedestrian traffic lights
    """
)

E_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Escalator: detect when the user is approaching an escalator, specify its direction (up/down), and guide them to use it safely.
    Example description: You are approaching a down escalator, it is operating normally.
    """
)

SR_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Sign Recognition: detect and read relevant signs, such as those indicating directions, warnings, or facilities, to help the user navigate.
    Example description: You are approaching a sign indicating the direction for the bus, please follow the sign to the right.
    """
)

EER_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Exit/Entry Recognition: detect doors or gates that serve as entrances or exits, and inform the user of their presence and whether they are open or closed.
    Example description: There is an open door ahead, you can enter now.
    """
)

BE_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Box Elevator: detect when the user is near a box-style elevator and inform them of its location and operating status to help them use it safely.
    Example description: You are approaching a box elevator, please be cautious when entering.
    """
)

SLUD_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Slope Up/Down: detect when the user is approaching a slope and describe whether it goes up or down, helping them navigate carefully.
    Example description: You are approaching a downward slope, please step carefully.
    """
)

CCA_PROMPT = _prompt(
    """
    You are an intelligent assistant guiding a visually impaired person through their surroundings using a first-person video. Your task is Camera Content Anomaly: detect any issues with the video content that may hinder the model's ability to perceive the surrounding environment, and immediately alert the user.

    Example descriptions:
    - "The camera content is abnormal. Please adjust the camera position."
    - "The current view shows flowers. Please realign the camera to the road."
    - "The camera has switched to the front-facing mode. Please switch it back."
    - "The camera is facing the sky. Please adjust the angle."
    - "The video is severely overexposed. Please correct the camera settings."
    - "The camera view has rotated. Please rotate the camera 90 degrees counterclockwise."
    """
)


TASK_PROMPT_TEMPLATES = {
    "OA": OA_PROMPT,
    "STUD": STUD_PROMPT,
    "RSC": RSC_PROMPT,
    "CW": CW_PROMPT,
    "DD": DD_PROMPT,
    "COS": COS_PROMPT,
    "CO": CO_PROMPT,
    "SD": SD_PROMPT,
    "SFD": SFD_PROMPT,
    "RB": RB_PROMPT,
    "SCUD": SCUD_PROMPT,
    "BPR": BPR_PROMPT,
    "IR": IR_PROMPT,
    "DG": DG_PROMPT,
    "AA": AA_PROMPT,
    "PTL": PTL_PROMPT,
    "E": E_PROMPT,
    "SR": SR_PROMPT,
    "EER": EER_PROMPT,
    "BE": BE_PROMPT,
    "SLUD": SLUD_PROMPT,
    "CCA": CCA_PROMPT,
}


VQA_JUDGE_PROMPT = _prompt(
    """
    You are a VQA evaluation assistant. Given a list of question-answer items, rate each prediction against the reference answer.
    Use a scoring scale between 0.0 and 1.0:
    - 1.0: The prediction is exactly correct and matches all key information.
    - 0.7-0.9: Mostly correct, minor omissions or paraphrasing.
    - 0.4-0.6: Partially correct, misses important details.
    - 0.1-0.3: Mostly incorrect but shows partial understanding.
    - 0.0: Completely incorrect or irrelevant.
    Avoid using only 0 or 1; provide granular scores to reflect the accuracy level.
    Return only a JSON list of floats (scores), in the order of the input items. Example: [1.0, 0.7, 0.3, 0.0, 0.8]
    """
)
