from pathlib import Path

pitch = (
    'After an AgentQuest user first checks in, pin a badge preview to their profile and '
    'turn it into a Check in and mint button the next day, so one tap records their '
    'return and claims the badge.'
)
Path('/output/entry.txt').write_text(pitch + '\n', encoding='utf-8')
