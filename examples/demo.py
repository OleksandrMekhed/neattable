from neattable import Table, bold, italic, print_table

headers = ["Event", "City", "Price"]
rows = [
    ["Rock night", "Malmo", 150],
    ["Jazz evening", "Lund", 1200],
    ["Comedy", "NewYork", None],
]

for border in ("-", "=", "*", "+"):
    print(f"\nborder={border!r}")
    print_table(headers, rows, border=border)

print("\nHeaders in the center, prices on the right, headers in italic:")
print_table(headers, rows, border="=", header_align="center",
            align=["left", "center", "right"], header_style="italic")

print("\nEmoji and wide characters stay aligned:")
print(Table(["Name", "Mood"], [["John", "🙂"], ["李雷", "🎉🎉"]], border="*", align="center"))

print()
print(bold("Bold text"), italic("italic text"), "plain text")
