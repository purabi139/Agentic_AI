
import os
import logging
from dotenv import load_dotenv
load_dotenv()

from crewai import Crew
from src.mom_ai_agent.agents.summarizer import build as build_summarizer
from src.mom_ai_agent.agents.extractor import build as build_extractor
from src.mom_ai_agent.tasks.summarize_task import build as build_summarize_task
from src.mom_ai_agent.tasks.extract_task import build as build_extract_task
from src.mom_ai_agent.agents.formatter import build as build_formatter
from src.mom_ai_agent.tasks.format_task import build as build_format_task
import os, json
from datetime import datetime
from src.mom_ai_agent.tools.transcriber import transcribe_audio

INPUT_DIR = "data/meeting1.txt"

OUTPUT_DIR = "output/json"

USE_AUDIO = True

AUDIO_FILE = "data/audio/meeting-clip1.mp3"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler()]
)

def load_meeting_data():
    transcript = []
    try:
        logging.info(f"Transcribing from audio file {AUDIO_FILE}")
        audio_text = transcribe_audio(AUDIO_FILE)
        if audio_text:
            transcript.append(audio_text)
    except FileNotFoundError:
        logging.warning(f"⚠️ Audio file {AUDIO_FILE} not found, skipping.")
    except Exception as e:
        logging.error(f"❌ Error processing audio: {e}")

    try:
        with open(INPUT_DIR, "r", encoding="utf-8") as f:
            logging.info(f"📄 Reading notes from {INPUT_DIR}")
            transcript.append(f.read())
    except FileNotFoundError:
        logging.warning(f"⚠️ Notes file {INPUT_DIR} not found, skipping.")
    except Exception as e:
        logging.error(f"❌ Error reading notes: {e}")

    # Merge transcript sources
    parts = [t for t in transcript if t]
    final_text = "\n\n".join(parts).strip()
    if not final_text:
        raise ValueError("❌ No input sources found (no audio or text).")

    return final_text

#def load_transcript():

 #   if USE_AUDIO:
    #    print(f"==============Trnsacribing {AUDIO_FILE}===============")
        #return transcribe_audio(AUDIO_FILE)
    #else:
       # try:
           # with open(INPUT_DIR ,"r" ,encoding="utf-8") as f:
  #               return f.read()
    #    except FileNotFoundError:
 #            print(f"Error: File {INPUT_DIR} not found.")
 #            return None


def save_output(result):

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = os.path.join(OUTPUT_DIR, f"mom_{timestamp}.json")

    # Convert CrewOutput to string first
    result_str = str(result)
    
    # result might be a string → ensure valid JSON before saving
    try:
        data = json.loads(result_str)
    except Exception:
        # If CrewAI returned text, wrap it
        data = {"mom_output": result_str}

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"\n✅ Saved MoM to {output_file}\n")

def run():
    formatter = build_formatter()

    try:
        transcript = load_meeting_data()
    except Exception as e:
        logging.error(f"❌ Error loading meeting data: {e}")
        return
        
    print(f"\n==== INPUT TRANSCRIPT ====\n")
    print(transcript)
    print("\n==== END OF INPUT TRANSCRIPT ====\n")
    
    summarizer = build_summarizer()
    extractor = build_extractor()

    t1 = build_summarize_task(summarizer)
    t2 = build_extract_task(extractor)
    t3 = build_format_task(formatter)
    
    # Set up task dependencies
    t2.context = [t1]
    t3.context = [t1, t2]

    crew = Crew(
        agents=[summarizer, extractor, formatter],
        tasks=[t1, t2, t3],
        verbose=True,
    )

    result = crew.kickoff(inputs={"transcript": transcript})
    print("\n==== FINAL FOMATTED OUTPUT ====\n")
    print(result)
    save_output(result)

if __name__ == "__main__":
    run()