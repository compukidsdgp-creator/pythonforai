import json,torch,soundfile as sf; from pathlib import Path
from parler_tts import ParlerTTSForConditionalGeneration; from transformers import AutoTokenizer
D=json.load(open("studio/bengali/pfa_phone_distraction.json")); mid="ai4bharat/indic-parler-tts"
m=ParlerTTSForConditionalGeneration.from_pretrained(mid); tok=AutoTokenizer.from_pretrained(mid); dt=AutoTokenizer.from_pretrained(m.config.text_encoder._name_or_path)
d=dt("Arjun speaks Bengali with a clear, confident and expressive tone at a moderate pace, like a friendly teacher explaining to students. The recording is very clear with no background noise.",return_tensors="pt"); o=Path("studio/bengali/arjun"); o.mkdir(parents=True,exist_ok=True)
for sc in D:
    for i,t in enumerate(D[sc],1):
        p=tok(t,return_tensors="pt")
        for seed in (7,21):
            torch.manual_seed(seed)
            with torch.no_grad(): a=m.generate(input_ids=d.input_ids,attention_mask=d.attention_mask,prompt_input_ids=p.input_ids,prompt_attention_mask=p.attention_mask)
            sf.write(o/f"{sc}_{i}_{seed}.flac",a.cpu().numpy().squeeze(),m.config.sampling_rate); print("ok",sc,i,seed,flush=True)
