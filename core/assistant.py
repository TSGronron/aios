import sqlite3

conn = sqlite3.connect("memory.db")
cur = conn.cursor()

while True:
	print("\n=== AI OS Assistant ===")
	print("1.Add learning log")
	print("2.Show logs")
	print("3.Exit")

	choice = input("> ")

	if choice == "1":
		log = input("Learning log: ")

		cur.execute(
			"INSERT INTO notes (content) VALUES (?)",
			(log,)
		)

		print("Saved.")
	elif choice == "2":
		cur.execute("SELECT * FROM noets")

		rows = cur.fetchall()

		for row in rows:
			print(row)

	elif choice == "3":
		break

conn.close()
