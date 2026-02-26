import sys
import requests

BASE_URL = "https://api.github.com/users"


def command_handler() -> str:
    """Gets commands from CLI"""
    if len(sys.argv) == 1:
        username = input("Enter GitHub username: ")
        sys.argv.append(username)
    # if len(sys.argv) < 2:
    #     print("Username required.")
    #     return None
    return sys.argv[1]


def fetch_activity(username):
    url = f"{BASE_URL}/{username}/events"

    response = requests.get(url)

    if response.status_code == 404:
        print("User not found.")
        return None
    
    if response.status_code != 200:
        print("Error fetching data.")
        return None
    
    return response.json()


def format_event(event):
    event_type = event.get("type")
    repo_name = event.get("repo", {}).get("name")

    payload = event.get("payload", {})

    if event_type == "PushEvent":
        commits = payload.get("commits", [])
        return f"- Pushed {len(commits)} commits to {repo_name}"

    elif event_type == "IssuesEvent":
        action = payload.get("action")
        return f"- {action.capitalize()} an issue in {repo_name}"

    elif event_type == "WatchEvent":
        return f"- Starred {repo_name}"

    return None


def display_activity(events):
    if not events:
        print("No recent activity.")
        return
    
    for event in events[:10]:
        message = format_event(event)
        if message:
            print(message)


def main():
    username = command_handler()
    if not username:
        return
    
    events = fetch_activity(username)
    if not events:
        return
    
    display_activity(events)


if __name__ == "__main__":
    main()
