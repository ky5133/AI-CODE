from huggingface_hub import InferenceClient
from datetime import datetime
from PIL import Image
from config import HF_API_KEY
MODELS = [    
    "black-forest-labs/FLUX.1-schnell",
        "stabilityai/stable-diffusion-xl-base-1.0",
        "stable-diffusion-v1-5/stable-diffusion-v1-5",
        "CompVis/stable-diffusion-v1-4",
    ]

client = InferenceClient( provider="hf-inference",token=HF_API_KEY)
print(f"Primary Model: {MODELS[0]}")
print("Type 'quit' to exit\n")  

while True:
    prompt = input("Enter your prompt: ")
    if prompt.lower() in ["quit", "exit", "q"]:
        break
    if not prompt:
        continue
        
    print("Generating image...")
    image = None
    
    for model in MODELS:
        try:
            image = client.text_to_image(model=model, inputs=prompt)
            break
        except Exception as e:
          print("Executing Next.....")
          continue

            
    if image:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"generated_image_{timestamp}.png"
        image.save(filename)
        print(f"Image saved as {filename}")
        image.show()
        print()
    else:
        print("Failed to generate image.\n")

print("Goodbye!")