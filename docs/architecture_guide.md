# Prism Architecture Guide

This document explains how Prism is constructed and why its major components exist.

The goal is to make the system easier to understand, maintain, and expand as Prism grows.

---

## Current Processing Pipeline

Video File
    ↓
VideoInput
    ↓
Frame
    ↓
FrameProcessor
    ↓
Future Computer Vision Processing

---

## VideoInput

Location:

src/inputs/video_input.py

Purpose:

VideoInput is responsible for opening a video source and providing individual frames to the rest of Prism.

Why it exists:

Keeping video input separate prevents main.py from needing to know the technical details of how a video source works.

This also makes it easier to support different input sources later, such as:

- recorded video
- webcams
- network cameras
- other authorized video streams

---

## FrameProcessor

Location:

src/processing/frame_processor.py

Purpose:

FrameProcessor receives individual image frames and performs operations on them.

Current capability:

- Read frame dimensions

Current frame format:

OpenCV represents a color frame using:

(height, width, channels)

Example:

(1080, 1920, 3)

This means:

- height = 1080 pixels
- width = 1920 pixels
- channels = 3 color channels

---

## main.py

Location:

src/main.py

Purpose:

main.py coordinates the different Prism components.

It should control the overall flow of the application without containing all of the internal processing logic.

Current flow:

1. Create a VideoInput object.
2. Create a FrameProcessor object.
3. Open the video source.
4. Read frames one at a time.
5. Send frames to FrameProcessor.
6. Display the video.
7. Release the video when processing ends.

## Frame Processing Flow

A frame is first read from the video source.

The original frame is stored in:

frame

Prism can then create a processed version without destroying the original.

Example:

grayscale_frame = frame_processor.convert_to_grayscale(frame)

This keeps the original frame available while allowing Prism to create modified versions for analysis.