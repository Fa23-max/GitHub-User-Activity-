#!/usr/bin/env python3
"""
GitHub User Activity CLI
A command-line tool to fetch and display recent GitHub user activity.
"""

import requests
import click
import json
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.text import Text
from rich.panel import Panel
from typing import List, Dict, Optional

console = Console()

class GitHubActivityFetcher:
    """Class to handle GitHub API interactions and data processing."""
    
    def __init__(self):
        self.base_url = "https://api.github.com"
        self.session = requests.Session()
        self.session.headers.update({
            'Accept': 'application/vnd.github.v3+json',
            'User-Agent': 'GitHub-Activity-CLI/1.0'
        })
    
    def fetch_user_activity(self, username: str, limit: int = 10) -> List[Dict]:
        """
        Fetch recent activity for a GitHub user.
        
        Args:
            username: GitHub username
            limit: Maximum number of events to fetch
            
        Returns:
            List of activity events
        """
        url = f"{self.base_url}/users/{username}/events"
        
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            events = response.json()
            return events[:limit]
            
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 404:
                raise ValueError(f"User '{username}' not found")
            elif e.response.status_code == 403:
                raise ValueError("API rate limit exceeded. Please try again later.")
            else:
                raise ValueError(f"GitHub API error: {e.response.status_code}")
                
        except requests.exceptions.RequestException as e:
            raise ValueError(f"Network error: {str(e)}")
    
    def format_activity(self, events: List[Dict]) -> List[str]:
        """
        Format activity events into human-readable strings.
        
        Args:
            events: List of GitHub events
            
        Returns:
            List of formatted activity strings
        """
        formatted_activities = []
        
        for event in events:
            event_type = event.get('type', '')
            repo_name = event.get('repo', {}).get('name', 'Unknown')
            created_at = event.get('created_at', '')
            
            # Parse timestamp
            try:
                timestamp = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
                time_str = timestamp.strftime('%Y-%m-%d %H:%M')
            except:
                time_str = created_at
            
            activity_text = self._format_event_type(event_type, event, repo_name, time_str)
            if activity_text:
                formatted_activities.append(activity_text)
        
        return formatted_activities
    
    def _format_event_type(self, event_type: str, event: Dict, repo_name: str, time_str: str) -> Optional[str]:
        """Format specific event types into readable text."""
        
        if event_type == 'PushEvent':
            payload = event.get('payload', {})
            commits = payload.get('commits', [])
            commit_count = len(commits)
            branch = payload.get('ref', '').replace('refs/heads/', '')
            
            if commit_count == 1:
                return f"📝 Pushed 1 commit to {repo_name} ({branch}) - {time_str}"
            else:
                return f"📝 Pushed {commit_count} commits to {repo_name} ({branch}) - {time_str}"
        
        elif event_type == 'IssuesEvent':
            action = event.get('payload', {}).get('action', '')
            issue = event.get('payload', {}).get('issue', {})
            issue_title = issue.get('title', 'Untitled')[:50]
            
            if action == 'opened':
                return f"🐛 Opened issue '{issue_title}' in {repo_name} - {time_str}"
            elif action == 'closed':
                return f"✅ Closed issue '{issue_title}' in {repo_name} - {time_str}"
            else:
                return f"🔧 {action.title()} issue '{issue_title}' in {repo_name} - {time_str}"
        
        elif event_type == 'PullRequestEvent':
            action = event.get('payload', {}).get('action', '')
            pr = event.get('payload', {}).get('pull_request', {})
            pr_title = pr.get('title', 'Untitled')[:50]
            
            if action == 'opened':
                return f"🔀 Opened PR '{pr_title}' in {repo_name} - {time_str}"
            elif action == 'closed':
                return f"🔀 Closed PR '{pr_title}' in {repo_name} - {time_str}"
            else:
                return f"🔀 {action.title()} PR '{pr_title}' in {repo_name} - {time_str}"
        
        elif event_type == 'WatchEvent':
            return f"⭐ Starred {repo_name} - {time_str}"
        
        elif event_type == 'ForkEvent':
            return f"🍴 Forked {repo_name} - {time_str}"
        
        elif event_type == 'CreateEvent':
            ref_type = event.get('payload', {}).get('ref_type', '')
            if ref_type == 'repository':
                return f"🆕 Created repository {repo_name} - {time_str}"
            elif ref_type == 'branch':
                return f"🌿 Created branch in {repo_name} - {time_str}"
        
        elif event_type == 'DeleteEvent':
            ref_type = event.get('payload', {}).get('ref_type', '')
            if ref_type == 'branch':
                return f"🗑️ Deleted branch in {repo_name} - {time_str}"
        
        elif event_type == 'ReleaseEvent':
            release = event.get('payload', {}).get('release', {})
            tag_name = release.get('tag_name', 'Unknown')
            return f"🚀 Released {tag_name} of {repo_name} - {time_str}"
        
        else:
            return f"📋 {event_type.replace('Event', '')} activity in {repo_name} - {time_str}"


@click.command()
@click.argument('username')
@click.option('--limit', '-l', default=10, help='Maximum number of activities to display (default: 10)')
@click.option('--json', 'output_json', is_flag=True, help='Output in JSON format')
def main(username: str, limit: int, output_json: bool):
    """
    Fetch and display recent GitHub activity for a user.
    
    USERNAME: GitHub username to fetch activity for
    """
    try:
        # Initialize the fetcher
        fetcher = GitHubActivityFetcher()
        
        # Fetch user activity
        console.print(f"[blue]Fetching activity for [bold]{username}[/bold]...[/blue]")
        events = fetcher.fetch_user_activity(username, limit)
        
        if not events:
            console.print(f"[yellow]No recent activity found for {username}[/yellow]")
            return
        
        if output_json:
            # Output raw JSON
            console.print(json.dumps(events, indent=2))
        else:
            # Format and display activities
            activities = fetcher.format_activity(events)
            
            # Create a nice display
            panel_title = f"Recent Activity for {username}"
            activity_text = "\n".join(activities)
            
            panel = Panel(
                activity_text,
                title=panel_title,
                border_style="blue",
                padding=(1, 2)
            )
            
            console.print(panel)
            
            # Show summary
            console.print(f"\n[green]✓ Displayed {len(activities)} recent activities[/green]")
    
    except ValueError as e:
        console.print(f"[red]Error: {str(e)}[/red]")
        raise click.Abort()
    
    except Exception as e:
        console.print(f"[red]Unexpected error: {str(e)}[/red]")
        raise click.Abort()


if __name__ == '__main__':
    main()
