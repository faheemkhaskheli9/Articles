"""Measure how far recording identity alone can carry a clip classifier."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class Clip:
    recording: int
    index: int
    label: str


def fixture():
    clips = []
    for recording in range(12):
        dominant = "writing" if recording % 2 == 0 else "speaking"
        minority = "speaking" if dominant == "writing" else "writing"
        for index in range(20):
            clips.append(Clip(recording, index, minority if index % 5 == 0 else dominant))
    return clips


def score(train, test):
    counts = defaultdict(Counter)
    overall = Counter()
    for clip in train:
        counts[clip.recording][clip.label] += 1
        overall[clip.label] += 1
    if not overall or not test:
        raise ValueError("Both splits need clips")

    def predict(recording):
        votes = counts.get(recording, overall)
        return min(votes, key=lambda label: (-votes[label], label))

    return Fraction(sum(predict(c.recording) == c.label for c in test), len(test))


def compare():
    clips = fixture()
    for name, held_out in [
        ("Within recording", lambda c: c.index % 4 == 0),
        ("Unseen recording", lambda c: c.recording >= 8),
    ]:
        train = [c for c in clips if not held_out(c)]
        test = [c for c in clips if held_out(c)]
        overlap = {c.recording for c in train} & {c.recording for c in test}
        print(f"{name}: {float(score(train, test)):.0%} on {len(test)} clips, "
              f"{len(overlap)} shared recordings")


if __name__ == "__main__":
    compare()
