import runpod

def handler(job):
    job_input = job["input"]

    # pretend user sent an image URL
    image_url = job_input.get("image")

    return {
        "status": "success",
        "message": "Image received",
        "image_url": image_url
    }

runpod.serverless.start({"handler": handler})
