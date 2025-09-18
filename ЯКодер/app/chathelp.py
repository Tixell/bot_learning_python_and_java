import torch
import asyncio
from transformers import GPTNeoForCausalLM, GPT2Tokenizer
from deep_translator import GoogleTranslator

#загрузка модели и токенизатора
model_path = 'fine_tuned_gpt_neo_java'

tokenizer = GPT2Tokenizer.from_pretrained(model_path)
model = GPTNeoForCausalLM.from_pretrained(model_path)

#используем то, что быстрее
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model.to(device)
model.eval()

def translate_text(text, src, dest):
    #перевод текста с использованием deep translator
    try:
        return GoogleTranslator(source=src, target=dest).translate(text)
    except Exception as e:
        print(f"Ошибка перевода: {e}")
        return text


#генерации ответов
def generate_response(prompt, max_length=512):
    inputs = tokenizer.encode(prompt, return_tensors='pt', truncation=True, max_length=1024).to(device)

    with torch.no_grad():
        outputs = model.generate(
            input_ids=inputs,
            max_length=inputs.shape[1] + max_length,
            num_return_sequences=1,
            temperature=0.7,  #для улучшения креатива, поднять
            top_p=0.9,  #юзаю nucleus sampling
            repetition_penalty=1.2,  #вероятность повторк меньше
            no_repeat_ngram_size=3,
            pad_token_id=tokenizer.eos_token_id
        )
        generated_text = tokenizer.decode(outputs[0], skip_special_tokens=True)
        response = generated_text[len(prompt):].strip()
        return response


async def async_generate_response(prompt, max_length=512):
    inputs = tokenizer.encode(prompt, return_tensors='pt', truncation=True, max_length=1024).to(device)
    with torch.no_grad():
        outputs = await asyncio.to_thread(model.generate,  # Используем asyncio.to_thread для синхронной части
            input_ids=inputs,
            max_length=inputs.shape[1] + max_length,
            num_return_sequences=1,
            temperature=0.7,
            top_p=0.9,
            repetition_penalty=1.2,
            no_repeat_ngram_size=3,
            pad_token_id=tokenizer.eos_token_id
        )
        generated_text = tokenizer.decode(outputs[0], skip_special_tokens=True)
        response = generated_text[len(prompt):].strip()
        return response
    
model_path = 'fine_tuned_gpt_neo_java'
tokenizer = GPT2Tokenizer.from_pretrained(model_path)
model = GPTNeoForCausalLM.from_pretrained(model_path)
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model.to(device)
model.eval()




