import sys
import os
import json
from rag_pipeline import RAGPipeline

def main():
    # Resolve local path for data
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(base_dir, "mock_data.json")
    
    print("======================================================================")
    print("ENTERPRISE RAG INTELLIGENCE PLATFORM - TEST ENVIRONMENT")
    print("======================================================================")
    print(f"Loading knowledge base documents from: {data_path}")
    
    if not os.path.exists(data_path):
        print(f"Error: Could not locate mock_data.json at {data_path}. Exiting.")
        sys.exit(1)
        
    pipeline = RAGPipeline(data_path)
    print(f"Successfully indexed knowledge base. Created {len(pipeline.chunks)} semantic text chunks.")
    print("Ready to process natural language queries. Type 'exit' to terminate.")
    print("----------------------------------------------------------------------")
    
    # Pre-loaded queries for ease of testing
    sample_queries = [
        "What are the remote work policy cap limits and rules for 2026?",
        "Explain our database security and data encryption requirements",
        "How does our Kong API Gateway and microservice stack handle scaling?",
        "What Pinecone configurations and hybrid search settings are used?"
    ]
    
    print("Sample Queries to Try:")
    for idx, sq in enumerate(sample_queries):
        print(f" [{idx + 1}] {sq}")
    print("----------------------------------------------------------------------")

    while True:
        try:
            query = input("\nEnter search query (or type number 1-4 for sample): ").strip()
            if not query:
                continue
                
            if query.lower() in ["exit", "quit", "q"]:
                print("Closing RAG Test Environment.")
                break
                
            # Handle shorthand query selection
            if query in ["1", "2", "3", "4"]:
                query = sample_queries[int(query) - 1]
                print(f"Selected: \"{query}\"")

            print("\nExecuting RAG Ingestion & Inference Pipeline...")
            results = pipeline.run_pipeline(query)
            
            print("\n[Step 1] Query Expansion & Semantic Rewriting:")
            print(f"  Raw Query: {results['query']}")
            print(f"  Rewritten: {results['rewritten_query']}")
            
            print("\n[Step 2] Hybrid Retrieval & RRF Ranking (Reciprocal Rank Fusion):")
            for rank, chunk in enumerate(results['retrieved_chunks']):
                print(f"  Rank {rank+1}: {chunk['chunk_id']} (Score: {chunk['rrf_score']:.5f})")
                print(f"    Source: {chunk['source']}")
                print(f"    Text: \"{chunk['text'][:120]}...\"")
                
            print("\n[Step 3] Response Synthesis & Hallucination Guardrails:")
            print(f"  Self-Correction Logs: {results['unsupported_claims'] if results['unsupported_claims'] else 'No anomalies or hallucinations detected.'}")
            
            print("\n[Step 4] Generated Response with Document Citations:")
            print("-" * 70)
            print(results['response'])
            print("-" * 70)
            
            print("\n[Step 5] Citations Catalog:")
            for citation in results['citations']:
                print(f"  [{citation['index']}] {citation['title']}")
                print(f"      Resource: {citation['source']}")
                print(f"      Excerpt:  \"{citation['text']}\"")
                
            print("\n[Step 6] Ragas Framework Metrics:")
            metrics = results['ragas_evaluation']
            print(f"  Faithfulness (Factuality):    {metrics['faithfulness'] * 100:.1f}%")
            print(f"  Answer Relevance:            {metrics['answer_relevance'] * 100:.1f}%")
            print(f"  Context Recall (Retrieval):   {metrics['context_recall'] * 100:.1f}%")
            print("======================================================================")
            
        except KeyboardInterrupt:
            print("\nClosing RAG Test Environment.")
            break
        except Exception as e:
            print(f"An unexpected error occurred during execution: {str(e)}")

if __name__ == "__main__":
    main()
