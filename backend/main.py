from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

import os
import uuid
import re
import traceback
from fastapi.responses import JSONResponse

from transcribe import transcribe_video
from highlights import find_highlights
from subtitles import create_ass
from clipper import create_clip, burn_subtitles
from effects import generate_clip_visual_profile
from titles import generate_title
from download_video import download_video
from cleanup import cleanup_old_clips

from metadata import (
    generate_description,
    generate_hashtags,
)

app = FastAPI(title="ClipHunterAI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://clip-hunter-ai-project.vercel.app",
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =====================================
# Progress Tracking
# =====================================

progress = {
    "status": "Idle",
    "percent": 0
}

# =====================================
# CORS
# =====================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "*"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =====================================
# Folders
# =====================================

DOWNLOAD_FOLDER = "downloads"
CLIPS_FOLDER = "clips"

os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)
os.makedirs(CLIPS_FOLDER, exist_ok=True)
cleanup_old_clips()

# =====================================
# Static Files
# =====================================

app.mount(
    "/clips",
    StaticFiles(directory=CLIPS_FOLDER),
    name="clips",
)

app.mount(
    "/downloads",
    StaticFiles(directory=DOWNLOAD_FOLDER),
    name="downloads",
)

# =====================================
# Progress Endpoint
# =====================================

@app.get("/progress")
def get_progress():
    return progress

# =====================================
# Health Check
# =====================================

@app.get("/")
def root():
    return {
        "status": "online",
        "app": "ClipHunterAI"
    }

@app.get("/health")
def health():
    return {
        "status": "ok"
    }

# =====================================
# Upload Endpoint
# =====================================

@app.post("/upload")
async def upload_video(file: UploadFile = File(...)):
    try:
        ext = os.path.splitext(file.filename)[1]
        unique_filename = f"{uuid.uuid4()}{ext}"

        file_path = os.path.join(
            DOWNLOAD_FOLDER,
            unique_filename
        )

        with open(file_path, "wb") as buffer:
            buffer.write(await file.read())

        return {
            "success": True,
            "filename": unique_filename,
            "path": file_path,
        }

    except Exception as e:
        print("=" * 80)
        print("FULL TRACEBACK")
        print(traceback.format_exc())
        print("=" * 80)

        return JSONResponse(
                status_code=500,
                content={"detail": f"ERROR: {str(e)}"}
        )

# =====================================
# Transcription Endpoint
# =====================================

@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):
    try:
        ext = os.path.splitext(file.filename)[1]
        unique_filename = f"{uuid.uuid4()}{ext}"

        file_path = os.path.join(
            DOWNLOAD_FOLDER,
            unique_filename
        )

        with open(file_path, "wb") as buffer:
            buffer.write(await file.read())

        transcript = transcribe_video(file_path)

        return transcript

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

# =====================================
# Highlights Endpoint
# =====================================

@app.post("/highlights")
async def highlights(file: UploadFile = File(...)):
    try:
        ext = os.path.splitext(file.filename)[1]
        unique_filename = f"{uuid.uuid4()}{ext}"

        file_path = os.path.join(
            DOWNLOAD_FOLDER,
            unique_filename
        )

        with open(file_path, "wb") as buffer:
            buffer.write(await file.read())

        transcript = transcribe_video(file_path)

        results = find_highlights(
            transcript["segments"]
        )

        return results

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

# =====================================
# Generate Clips Endpoint
# =====================================

@app.post("/generate-clips")
async def generate_clips(
    file: UploadFile | None = File(None),
    video_url: str = Form(""),
    clip_length: int = Form(30),
):
    try:
        progress["status"] = "Starting..."
        progress["percent"] = 0

        print("=" * 60)
        print("NEW CLIP REQUEST")
        print("=" * 60)

        # =================================
        # Get Video
        # =================================

        if file:

            ext = os.path.splitext(file.filename)[1]
            unique_filename = f"{uuid.uuid4()}{ext}"

            file_path = os.path.join(
                DOWNLOAD_FOLDER,
                unique_filename
            )

            with open(file_path, "wb") as buffer:
                buffer.write(await file.read())

            print("File Uploaded")

        elif video_url:

            if not video_url.startswith(("http://", "https://")):
                raise HTTPException(
                    status_code=400,
                    detail="Invalid URL"
                )

            print(f"Downloading URL: {video_url}")

            file_path = download_video(video_url)

            print("URL Download Complete")

        else:
            raise HTTPException(
                status_code=400,
                detail="No file or URL supplied"
            )

        # =================================
        # Transcribe
        # =================================

        progress["status"] = "Transcribing Video..."
        progress["percent"] = 20

        print("STEP 1/5: Transcribing")

        transcript = transcribe_video(file_path)

        print("Transcription Complete")

        # =================================
        # Find Highlights
        # =================================

        progress["status"] = "Finding Highlights..."
        progress["percent"] = 40

        print("STEP 2/5: Finding Highlights")

        print(
            f"Requested clip length: "
            f"{clip_length} seconds"
        )

        highlights = find_highlights(
            transcript["segments"],
            clip_length
        )

        print(f"Found {len(highlights)} highlights")

        if len(highlights) == 0:
            return {
                "success": False,
                "message": "No highlights found."
            }

        # =================================
        # Create Clips
        # =================================

        clips = []

        progress["status"] = "Creating Clips..."
        progress["percent"] = 60

        print("STEP 3/5: Creating Clips")

        for index, highlight in enumerate(highlights):

            try:

                progress["status"] = (
                    f"Creating Clip {index + 1} of {len(highlights)}"
                )

                progress["percent"] = (
                    60 + int(
                        ((index + 1) / len(highlights)) * 30
                    )
                )

                print(
                    f"Clip {index + 1}/{len(highlights)}"
                )

                title = generate_title(
                    highlight["text"]
                )

                safe_title = re.sub(
                    r"[^a-zA-Z0-9 ]",
                    "",
                    title
                )

                safe_title = safe_title.replace(
                    " ",
                    "_"
                )

                description = generate_description(
                    highlight["text"]
                )

                hashtags = generate_hashtags(
                    highlight["text"]
                
                )
                safe_title = safe_title[:30]

                clip_id = f"{safe_title}_{index + 1}"

                clip_segments = []

                for segment in transcript["segments"]:

                    if (
                        segment["end"] >= highlight["start"]
                        and segment["start"] <= highlight["end"]
                    ):

                        clip_segments.append({
                            **segment,
                            "start": max(
                                0,
                                segment["start"] - highlight["start"]
                            ),
                            "end": max(
                                0,
                                segment["end"] - highlight["start"]
                            ),
                        })

                ass_path = os.path.join(
                    CLIPS_FOLDER,
                    f"{clip_id}.ass"
                )

                create_ass(
                    clip_segments,
                    ass_path
                )

                clip_path = os.path.join(
                    CLIPS_FOLDER,
                    f"{clip_id}.mp4"
                )

                create_clip(
                    file_path,
                    highlight["start"],
                    highlight["end"],
                    clip_path
                )

                captioned_path = clip_path.replace(
                    ".mp4",
                    "_captioned.mp4"
                )

                burn_subtitles(
                    clip_path,
                    ass_path,
                    captioned_path
                )

                profile = generate_clip_visual_profile(
                    highlight["text"],
                    highlight["score"]
                )

                clip_url = (
                    f"/clips/{os.path.basename(captioned_path)}"
                )

                clips.append({
                    "clip": clip_url,
                    "title": title,
                    "description": description,
                    "hashtags": hashtags,
                    "start": highlight["start"],
                    "end": highlight["end"],
                    "score": highlight["score"],
                    "viral_score": highlight.get(
                        "viral_score",
                        highlight["score"]
                    ),
                    "text": highlight["text"],
                    "visual_profile": profile,
                })

            except Exception as clip_error:

                print(
                    f"Clip {index + 1} failed:"
                )

                print(str(clip_error))
                continue

        # =================================
        # Complete
        # =================================

        print("STEP 4/5: Response Ready")

        cleanup_old_clips()

        print("STEP 5/5: Returning Clips")

        progress["status"] = "Completed ✅"
        progress["percent"] = 100

        return {
            "success": True,
            "total_clips": len(clips),
            "clips": clips,
        }

    except Exception as e:
        progress["status"] = "Failed ❌"
        progress["percent"] = 0

    print("=" * 80)
    print("FULL TRACEBACK")
    print(traceback.format_exc())
    print("=" * 80)

    return JSONResponse(
        status_code=500,
        content={"detail": f"ERROR: {str(e)}"}
    )