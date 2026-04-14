class AgenticProcessor:
    def __init__(self, model_manager):
        self.model_manager = model_manager
        self.context = []
        
    def process_query(self, query):
        """Process a user query using agentic AI approach"""
        # Add query to context
        self.context.append({"role": "user", "content": query})
        
        # Create prompt with context
        prompt = self._build_prompt()
        
        # Generate response using default model
        response = self.model_manager.generate_text(
            "mistralai/Mistral-7B-v0.1", 
            prompt, 
            max_length=300
        )
        
        if response:
            # Add response to context
            self.context.append({"role": "assistant", "content": response})
            return response
        else:
            return "Sorry, I couldn't process your query at the moment."
    
    def _build_prompt(self):
        """Build a prompt with context for the model"""
        prompt = "You are an intelligent web research assistant. Answer the following query with accurate, up-to-date information:\n\n"
        
        # Add recent context (last 3 exchanges)
        for item in self.context[-3:]:
            if item["role"] == "user":
                prompt += f"Query: {item['content']}\n"
            else:
                prompt += f"Response: {item['content']}\n"
                
        prompt += "\nProvide a comprehensive, factual answer:"
        return prompt
    
    def research_topic(self, topic):
        """Conduct research on a topic using agentic approach"""
        research_steps = [
            f"What is {topic}?",
            f"What are the key aspects of {topic}?",
            f"What are recent developments in {topic}?",
            f"What are credible sources for information about {topic}?"
        ]
        
        research_results = []
        for step in research_steps:
            result = self.process_query(step)
            research_results.append(result)
            
        # Synthesize findings
        synthesis_prompt = f"Synthesize the following research findings about {topic}:\n\n"
        for i, result in enumerate(research_results):
            synthesis_prompt += f"{i+1}. {result}\n\n"
        synthesis_prompt += "\nProvide a comprehensive summary:"
        
        final_result = self.model_manager.generate_text(
            "mistralai/Mistral-7B-v0.1",
            synthesis_prompt,
            max_length=500
        )
        
        return final_result if final_result else "Research completed but synthesis failed."