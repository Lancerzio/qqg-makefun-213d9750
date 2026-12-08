from pathlib import Path

output_path = Path('/output/entry.txt')

pitch = (
    'After an AgentQuest user first checks in, pin a badge preview to their profile and '
    'turn it into a one-tap "Check in & Mint" button the next day.'
)
output_path.write_text(pitch + '\n', encoding='utf-8')
