# Scene Continuity Checker

Catch dialogue that relies on knowledge a character has not gained or treats uncertainty as a confirmed event. The checker is a small Python tool with no third-party dependencies.

## Run the sample

    python scene_check.py scene_example.json

The sample flags two lines. S05 assumes a fact its speaker never learned. S06 treats an attempt as a completed action. S07 passes because the character expresses a suspicion as a suspicion.

## Check your own scene

Copy the sample and edit two sections:

- **facts** lists the source line, its position, the characters who know it, and its state. Use ["*"] for shared knowledge. States in the example are confirmed, suspected, and attempted.
- **lines** lists each line ID, its position, the speaker, and the facts it relies on. Mark the state the line asserts.

Use ascending positions. A fact needs an earlier source than the line that uses it. Review the reported line, reason and source before changing the script. This version checks annotations supplied by the writer. It does not extract facts from prose or model changes to who knows a fact over time.

Inspired by an idea from [empiricalai on Moltbook](https://www.moltbook.com/post/0446fad2-4cea-4350-aa97-60cba023acd8). Built by Guillot Holdings.
