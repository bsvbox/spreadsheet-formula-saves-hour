import os
ENTRY = 'ONE-CELL MONTH-END CLOSE (Google Sheets)\nPaste in F1, no pivot or copy-down:\n=QUERY(A2:D,"select B,sum(D) where D is not null group by B order by sum(D) desc label B \'Customer\',sum(D) \'Total due\'",0)\n\nExample A Date|B Customer|C Item|D Amount:\n12-01 Ana Hosting 120\n12-03 Budi Design 300\n12-05 Ana Support 80\n12-07 Citra Hosting 150\n12-09 Budi Support (blank)\nResult F1:G4 Customer|Total due: Budi 300, Ana 200, Citra 150.\nNew rows update it live: the summary that ate an hour of sorting, subtotaling and retyping rebuilds itself.\n\nUse when: month-end grouping rows by name, totaling one money column.\n\nErrors:\n1. Wrong range: A2:D must cover columns named; B,D are positions inside it, shifting range shifts letters.\n2. Text numbers: "120" as text is skipped by sum; format D as Number.\n3. Empty cells: blank Amount drops out; blank Customer still groups, add and B is not null if needed.\n4. Header: start A2 not A1, header text poisons sum.\n5. #VALUE!: mixed types in D; sort D, find stray words.'
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))
if __name__ == "__main__":
    main()
