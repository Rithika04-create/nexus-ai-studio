import re

def _fallback(text, method):
    words=re.findall(r"\w+|[^\w\s]",text,flags=re.UNICODE)
    tokens=[]
    for word in words:
        if method=="BPE":
            # Illustrative character-pair merges; not a trained production vocabulary.
            if len(word)>7: tokens.extend([word[:4],"##"+word[4:]])
            elif len(word)>4: tokens.extend([word[:3],"##"+word[3:]])
            else: tokens.append(word)
        elif method=="WordPiece":
            if len(word)>6: tokens.extend([word[:4],"##"+word[4:]])
            else: tokens.append(word)
        else:
            if word.isalnum() and len(word)>6: tokens.extend(["▁"+word[:4],word[4:]])
            else: tokens.append("▁"+word if word.isalnum() else word)
    return tokens

def compare_tokenizers(text):
    out={}
    try:
        from tokenizers import Tokenizer, models, pre_tokenizers, trainers
        from tokenizers.normalizers import NFKC
        tok=Tokenizer(models.BPE(unk_token="[UNK]")); tok.normalizer=NFKC(); tok.pre_tokenizer=pre_tokenizers.ByteLevel()
        trainer=trainers.BpeTrainer(vocab_size=250,special_tokens=["[UNK]"])
        tok.train_from_iterator([text]*4,trainer=trainer); toks=tok.encode(text).tokens
        out["BPE"]={"tokens":toks,"count":len(toks),"note":"Trained byte-level BPE on the supplied sample."}
    except Exception:
        toks=_fallback(text,"BPE"); out["BPE"]={"tokens":toks,"count":len(toks),"note":"Illustrative fallback; install tokenizers for a trained BPE demo."}
    try:
        from tokenizers import Tokenizer, models, pre_tokenizers, trainers
        from tokenizers.normalizers import NFKC
        tok=Tokenizer(models.WordPiece(unk_token="[UNK]")); tok.normalizer=NFKC(); tok.pre_tokenizer=pre_tokenizers.Whitespace()
        trainer=trainers.WordPieceTrainer(vocab_size=250,special_tokens=["[UNK]"],min_frequency=1)
        tok.train_from_iterator([text]*4,trainer=trainer); toks=tok.encode(text).tokens
        out["WordPiece"]={"tokens":toks,"count":len(toks),"note":"Trained WordPiece vocabulary on the supplied sample."}
    except Exception:
        toks=_fallback(text,"WordPiece"); out["WordPiece"]={"tokens":toks,"count":len(toks),"note":"Illustrative fallback; install tokenizers for trained WordPiece."}
    try:
        import sentencepiece as spm
        import tempfile, os
        with tempfile.TemporaryDirectory() as d:
            corpus=os.path.join(d,"corpus.txt"); prefix=os.path.join(d,"sp")
            with open(corpus,"w",encoding="utf-8") as f: f.write((text+"\n")*20)
            spm.SentencePieceTrainer.train(input=corpus,model_prefix=prefix,vocab_size=max(16,min(250,len(set(text))+8)),model_type="unigram",hard_vocab_limit=False,minloglevel=2)
            sp=spm.SentencePieceProcessor(model_file=prefix+".model"); toks=sp.encode(text,out_type=str)
        out["SentencePiece"]={"tokens":toks,"count":len(toks),"note":"Trained SentencePiece Unigram model on the supplied sample."}
    except Exception:
        toks=_fallback(text,"SentencePiece"); out["SentencePiece"]={"tokens":toks,"count":len(toks),"note":"Illustrative fallback; install sentencepiece for trained SentencePiece."}
    return out