
from core.memory import init_db, save_note, get_notes
from tools.system import format_system_status


def run():
    init_db()

    while True:
        print("\n=== AIOS Assistant ===")
        print("1. 記憶を追加")
        print("2. 記憶を確認")
        print("3. PCの状態を確認")
        print("4. 終了")

        choice = input("> ").strip()

        if choice == "1":
            content = input("記憶する内容: ").strip()

            if content:
                save_note(content)
                print("記憶しました。")
            else:
                print("内容を入力してください。")

        elif choice == "2":
            notes = get_notes()

            if not notes:
                print("まだ記憶がありません。")

            for note_id, content in notes:
                print(f"{note_id}: {content}")

        elif choice == "3":
            print(format_system_status())

        elif choice == "4":
            print("AIOSを終了します。")
            break

        else:
            print("無効な入力です。")


if __name__ == "__main__":
    run()
