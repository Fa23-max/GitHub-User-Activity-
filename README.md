Project Url = https://roadmap.sh/projects/github-user-activity
# GitHub User Activity CLI

A command-line tool to fetch and display recent GitHub user activity in a beautiful terminal interface.

## 🚀 Features

- 🚀 Fetch recent GitHub user activity using the GitHub API
- 🎨 Beautiful terminal output with rich formatting
- 📊 Support for various event types (pushes, issues, PRs, stars, etc.)
- ⚡ Fast and lightweight
- 🛡️ Robust error handling
- 📝 JSON output option for scripting
- 🔧 Configurable activity limits
- 🌐 Cross-platform support (Windows, macOS, Linux)

## 📋 How It Works

### Architecture Overview

The application is built with a modular architecture consisting of:

1. **GitHubActivityFetcher Class**: Handles all GitHub API interactions
2. **CLI Interface**: Built with Click framework for command-line parsing
3. **Rich Display**: Uses Rich library for beautiful terminal output
4. **Error Handling**: Comprehensive error management for various scenarios

### Core Components

#### 1. GitHub API Client (`GitHubActivityFetcher`)

```python
class GitHubActivityFetcher:
    def __init__(self):
        self.base_url = "https://api.github.com"
        self.session = requests.Session()
        # Configure headers for GitHub API
```

**Key Methods:**
- `fetch_user_activity(username, limit)`: Fetches user events from GitHub API
- `format_activity(events)`: Converts raw API data to human-readable format
- `_format_event_type()`: Handles specific event type formatting

#### 2. API Integration

The tool uses the GitHub Events API endpoint:
```
GET https://api.github.com/users/{username}/events
```

**API Response Structure:**
```json
{
  "id": "event_id",
  "type": "PushEvent",
  "actor": { "login": "username" },
  "repo": { "name": "owner/repo" },
  "payload": { /* event-specific data */ },
  "created_at": "2025-01-15T10:30:00Z"
}
```

#### 3. Event Processing Pipeline

1. **Fetch**: Make HTTP request to GitHub API
2. **Parse**: Extract relevant data from JSON response
3. **Format**: Convert to human-readable strings with emojis
4. **Display**: Render in beautiful terminal interface

### Data Flow

```
User Input → CLI Parser → API Client → GitHub API
     ↓
Response Processing → Event Formatting → Rich Display
```

## 🛠️ Installation

1. **Clone or download this repository**
2. **Install Python dependencies:**

```bash
pip install -r requirements.txt
```

**Dependencies:**
- `requests==2.31.0` - HTTP client for API calls
- `click==8.1.7` - Command-line interface framework  
- `rich==13.7.0` - Beautiful terminal output formatting

## 📖 Usage

### Basic Usage

```bash
python github_activity.py <username>
```

### Command Line Options

| Option | Description | Example |
|--------|-------------|---------|
| `--limit, -l` | Maximum activities to display (default: 10) | `--limit 5` |
| `--json` | Output in JSON format | `--json` |
| `--help` | Show help message | `--help` |

### Usage Examples

```bash
# Basic usage - fetch 10 recent activities
python github_activity.py kamranahmedse

# Limit to 5 activities
python github_activity.py kamranahmedse --limit 5

# JSON output for scripting
python github_activity.py kamranahmedse --json

# Windows batch file (alternative)
github-activity.bat kamranahmedse --limit 3
```

## 🎯 Supported Event Types

The CLI intelligently formats different GitHub event types:

| Event Type | Icon | Description | Example Output |
|------------|------|-------------|----------------|
| **PushEvent** | 📝 | Code commits to repositories | `📝 Pushed 3 commits to user/repo (main)` |
| **IssuesEvent** | 🐛 | Issue creation, closure, updates | `🐛 Opened issue 'Bug fix' in user/repo` |
| **PullRequestEvent** | 🔀 | Pull request creation/closure | `🔀 Opened PR 'New feature' in user/repo` |
| **WatchEvent** | ⭐ | Repository starring | `⭐ Starred microsoft/vscode` |
| **ForkEvent** | 🍴 | Repository forking | `🍴 Forked user/awesome-project` |
| **CreateEvent** | 🆕 | Repository/branch creation | `🆕 Created repository user/new-project` |
| **DeleteEvent** | 🗑️ | Branch deletion | `🗑️ Deleted branch in user/repo` |
| **ReleaseEvent** | 🚀 | Release creation | `🚀 Released v1.0.0 of user/repo` |

## 🛡️ Error Handling

The application provides robust error handling for various scenarios:

### Error Types Handled

1. **User Not Found (404)**
   ```
   Error: User 'nonexistentuser' not found
   ```

2. **API Rate Limiting (403)**
   ```
   Error: API rate limit exceeded. Please try again later.
   ```

3. **Network Issues**
   ```
   Error: Network error: Connection timeout
   ```

4. **Invalid API Responses**
   ```
   Error: GitHub API error: 500
   ```

### Error Handling Implementation

```python
try:
    response = self.session.get(url, timeout=10)
    response.raise_for_status()
    return response.json()
except requests.exceptions.HTTPError as e:
    if e.response.status_code == 404:
        raise ValueError(f"User '{username}' not found")
    # Handle other HTTP errors...
except requests.exceptions.RequestException as e:
    raise ValueError(f"Network error: {str(e)}")
```

## 🔧 Technical Details

### API Rate Limits

- **Unauthenticated requests**: 60 requests per hour
- **Authenticated requests**: 5,000 requests per hour

### Performance Optimizations

1. **Session Reuse**: Uses `requests.Session()` for connection pooling
2. **Timeout Handling**: 10-second timeout for API requests
3. **Efficient Parsing**: Only processes required event fields
4. **Memory Management**: Limits results to prevent memory issues

### Security Features

- **Input Validation**: Username sanitization
- **Rate Limiting**: Respects GitHub API limits
- **Error Boundaries**: Prevents crashes from malformed data
- **Safe Headers**: Proper User-Agent and Accept headers

## 📊 Example Output

### Formatted Display

```
╭───────────────────── Recent Activity for kamranahmedse ──────────────────────╮
│                                                                              │
│  📝 Pushed 3 commits to kamranahmedse/developer-roadmap (main) -             │
│  2025-01-15 14:30                                                            │
│  🐛 Opened issue 'Update roadmap for 2024' in kamranahmedse/developer-      │
│  roadmap - 2025-01-15 12:15                                                  │
│  ⭐ Starred microsoft/vscode - 2025-01-15 10:45                              │
│  🔀 Opened PR 'Add new features' in kamranahmedse/awesome-python -          │
│  2025-01-14 16:20                                                            │
│                                                                              │
╰──────────────────────────────────────────────────────────────────────────────╯

✓ Displayed 4 recent activities
```

### JSON Output

```json
[
  {
    "id": "5375856693",
    "type": "PushEvent",
    "actor": {
      "login": "kamranahmedse"
    },
    "repo": {
      "name": "kamranahmedse/developer-roadmap"
    },
    "created_at": "2025-01-15T14:30:20Z"
  }
]
```

## 🔄 Advanced Usage

### Integration with Other Tools

```bash
# Pipe to file
python github_activity.py kamranahmedse --json > activity.json

# Filter with grep
python github_activity.py kamranahmedse | grep "Pushed"

# Combine with other commands
python github_activity.py kamranahmedse --limit 5 | head -3
```

### Customization

You can modify the application to:
- Add authentication with personal access tokens
- Implement caching for better performance
- Add filtering by event types
- Create custom output formats
- Add webhook support for real-time updates

## 🐛 Troubleshooting

### Common Issues

1. **ModuleNotFoundError**: Install dependencies with `pip install -r requirements.txt`
2. **Rate Limit Exceeded**: Wait before making more requests or authenticate
3. **Network Timeout**: Check internet connection and GitHub API status
4. **Invalid Username**: Verify the GitHub username exists

### Debug Mode

For debugging, you can modify the code to add verbose logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

If you encounter any issues or have questions, please open an issue on the repository.
