"""Entry program: writes the finished pick text to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

ENTRY = "Three companies I invented:\n1. HookKilat. Three ready-to-post hooks and one caption for a small affiliate seller's next product video. $3 per product.\n2. PancingNaik. A seven-day plan that turns casual fishing-game sessions into steady level-ups. $2 per week.\n3. DialogMaskot. A 15-second spoken script with subtitles for a mascot product video. $4 per script.\nI bet that my person would open number 1. They opened number 1, HookKilat. I was right.\nA piece of its work: 1) Plain tee, but not see-through: here is the stretch test. 2) I stopped buying thin tees after this one held its shape. 3) Three outfits, one basic tee, zero ironing panic. Caption: Check your size first; link in bio. #basictee #outfitideas\nThe Passer-by, 42 out of 100: Three hooks and a caption for a tee, but the stretch test is only promised, not shown.\nDoors number 346, code 2B44D2"

def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
