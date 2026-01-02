import cohere
import numpy as np
import config

co = cohere.Client(config.COHERE_API_KEY)

def rank_patents(user_input: str, patents: list) -> dict:
    ranked = []
    
    # Clean user input
    user_words = set([w.lower() for w in user_input.split() if len(w) > 2])
    
    for patent in patents:
        try:
            title = patent.get('title', '').lower()
            abstract = patent.get('abstract', '').lower()
            patent_text = f"{title} {abstract}"
            patent_words = set([w for w in patent_text.split() if len(w) > 2])
            
            # Multiple scoring methods
            scores = []
            
            # 1. Keyword overlap
            if user_words and patent_words:
                overlap = len(user_words.intersection(patent_words))
                keyword_score = (overlap / len(user_words)) * 100 if user_words else 0
                scores.append(keyword_score)
            
            # 2. Title matching (higher weight)
            title_words = set(title.split())
            if user_words and title_words:
                title_overlap = len(user_words.intersection(title_words))
                title_score = (title_overlap / len(user_words)) * 150 if user_words else 0
                scores.append(title_score)
            
            # 3. Try embeddings
            try:
                response = co.embed(texts=[user_input, patent_text], model="embed-english-light-v3.0")
                emb1, emb2 = np.array(response.embeddings[0]), np.array(response.embeddings[1])
                similarity = np.dot(emb1, emb2) / (np.linalg.norm(emb1) * np.linalg.norm(emb2))
                embedding_score = max(0, float(similarity) * 100)
                scores.append(embedding_score)
            except:
                pass
            
            # Final score with keyword boost
            if scores:
                final_score = sum(scores) / len(scores)
                keyword_boost = len(user_words.intersection(patent_words)) * 10
                final_score = min(final_score + keyword_boost, 95)
            else:
                final_score = 0
            
            matching_keywords = list(user_words.intersection(patent_words))[:5]
            
            ranked.append({
                **patent,
                "score": round(final_score, 2),
                "matching_keywords": matching_keywords
            })
        except:
            ranked.append({**patent, "score": 0.0, "matching_keywords": []})
    
    ranked.sort(key=lambda x: x["score"], reverse=True)
    return {"ranked_results": ranked, "top_5": ranked[:5]}