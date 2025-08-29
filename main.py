from wakemyai import listen_for_command
from generate_positive import process_command_with_gemini
from vlc_api_handle import control_vlc, map_to_vlc_action

if __name__ == "__main__":
    while True:
        command = listen_for_command()
        if not command:
            continue

        parsed = process_command_with_gemini(command)
        print(f"Parsed: {parsed}")

        if parsed["action"] != "unknown":
            vlc_action = map_to_vlc_action(parsed["action"])
            if vlc_action:
                control_vlc(vlc_action, parsed.get("value"))
            else:
                print("Unknown VLC action.")
        else:
            print("Command unclear.")
