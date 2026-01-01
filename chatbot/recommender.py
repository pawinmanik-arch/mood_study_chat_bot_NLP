import random
tips = {
    "happy": [
        "Keep up the good mood! Try challenging exercises today.",
        "Review your notes and share with friends!"
    ],
    "stressed": [
        "Take a short break and do some light reading.",
        "Focus on small tasks to reduce pressure."
    ],
    "neutral": [
        "Stay consistent, revise what you studied yesterday.",
        "Try practicing some problems now."
    ]
}

def suggest_tip(mood):
    return random.choice(tips.get(mood, ["Keep going!"]))
