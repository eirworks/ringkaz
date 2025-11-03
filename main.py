import os
import click
import re
from youtube_transcript_api import YouTubeTranscriptApi
from ringkaz.file.config import create_config_dir, save_config, get_base_dir
from ringkaz.constants import RINGKAZ_BASE_DIR_NAME
from ringkaz.ai.google_genai_module import send_google_genai_prompt

def get_video_id(url):
    """Extracts the YouTube video ID from a URL."""
    # Regex to capture the 11-character video ID from various YouTube URL formats
    # This regex is more robust and ensures group 1 is captured if a match is found.
    youtube_regex = re.compile(
        r'(?:https?://)?(?:www\.)?'  # Optional protocol and www.
        r'(?:youtube\.com/(?:[^/\n\s]+/\S+/|(?:v|e(?:mbed)?)/|.*[?&]v=)|'  # Domain and path variations
        r'youtu\.be/)'  # Shortened domain
        r'([\w-]{11})'  # The 11-character video ID
    )
    match = youtube_regex.search(url)
    if match:
        return match.group(1) # Group 1 is the video ID
    return None

def summarize_transcript(transcript_text: str) -> str:
    """
    Summarizes the given transcript text using Google Generative AI.
    Truncates text to 20,000 characters if it exceeds the limit.
    """
    MAX_TRANSCRIPT_LENGTH = 20000
    if len(transcript_text) > MAX_TRANSCRIPT_LENGTH:
        transcript_text = transcript_text[:MAX_TRANSCRIPT_LENGTH]
        click.echo("Transcript truncated to 20,000 characters for summarization.")

    prompt = f"Please summarize the following YouTube transcript:\n\n{transcript_text}"
    return send_google_genai_prompt(prompt)

@click.group()
def cli():
    """A CLI tool for summarizing YouTube videos."""
    # Ensure config directory exists before any commands are run
    create_config_dir() 
    pass

@cli.command()
@click.argument('url')
@click.option('-f', '--force', is_flag=True, help='Bypass check for existing summary file and force re-summarization.')
def summary(url, force):
    """
    Fetches YouTube transcript, summarizes it using Google GenAI,
    stores the summary, and prints it to the console.
    If a summary already exists, it loads and displays it, unless --force is used.
    """
    video_id = get_video_id(url)
    if not video_id:
        raise click.BadParameter('Invalid YouTube URL. Please provide a valid YouTube video URL.')
    
    summary_filename = f"{video_id}_summary.txt"
    summary_filepath = os.path.join(os.path.expanduser(f"~/{RINGKAZ_BASE_DIR_NAME}"), summary_filename)

    # Check if summary file already exists, and if --force is not used
    if not force and os.path.exists(summary_filepath):
        click.echo(f"Summary found for video ID {video_id}. Displaying existing summary:")
        try:
            with open(summary_filepath, 'r') as f:
                existing_summary = f.read()
            click.echo("\n--- Existing Summary ---")
            click.echo(existing_summary)
            click.echo(f"\nSummary loaded from: ~/{RINGKAZ_BASE_DIR_NAME}/{summary_filename}")
            return # Exit the function early
        except Exception as e:
            click.echo(f"Error loading existing summary: {e}")
            # Continue to re-generate if loading fails

    # If summary does not exist or --force is used, proceed with fetching and summarizing
    click.echo(f"Fetching transcript for video ID: {video_id}...")
    try:
        # Use the fetch method with specified languages
        transcript_list = YouTubeTranscriptApi().fetch(video_id, languages=['en', 'en-US', 'id', 'id-ID'])
        # Correctly access text from snippets
        transcript_text = " ".join([snippet.text for snippet in transcript_list.snippets])
        click.echo("Transcript fetched successfully.") # Added message
    except Exception as e:
        raise click.ClickException(f"Could not retrieve transcript: {e}")

    click.echo("Summarizing transcript...") # Added message
    
    summary_text = summarize_transcript(transcript_text)
    click.echo("Summarization complete.") # Added message
    
    # Store the summary in the base ringkaz directory
    save_config({"summary": summary_text}, filename=summary_filename, directory=os.path.expanduser(f"~/{RINGKAZ_BASE_DIR_NAME}"))
    
    click.echo("\n--- Summary ---")
    click.echo(summary_text)
    click.echo(f"\nSummary saved to: ~/{RINGKAZ_BASE_DIR_NAME}/{summary_filename}")

if __name__ == '__main__':
    cli()
