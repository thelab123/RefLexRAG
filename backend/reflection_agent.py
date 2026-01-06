import json
from typing import Dict, List, Any, Tuple
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from config import settings

class ReflectionAgent:
    """Agentic loop with reflection for high-quality answers with citations"""
    
    def __init__(self):
        # Initialize LLMgroq":
            self.llm = ChatGroq(
                groq_api_key=settings.groq_api_key,
                model_name="mixtral-8x7b-32768",
                temperature=0.2
            )
        elif settings.llm_provider == "
        if settings.llm_provider == "anthropic":
            self.llm = ChatAnthropic(
                api_key=settings.anthropic_api_key,
                model="claude-3-sonnet-20240229",
                temperature=0.2
            )
        else:
            self.llm = ChatOpenAI(
                api_key=settings.openai_api_key,
                model="gpt-4",
                temperature=0.2
            )
        
        # Generation prompt
        self.generation_prompt = PromptTemplate(
            input_variables=["context", "question"],
            template="""You are a helpful assistant answering questions based on provided documents.

CONTEXT:
{context}

QUESTION:
{question}

Provide a clear, direct answer based only on the context provided. If the answer isn't in the context, say so. Include specific quotes or references to support your answer."""
        )
        
        # Quality evaluation prompt
        self.evaluation_prompt = PromptTemplate(
            input_variables=["context", "question", "answer"],
            template="""Evaluate the quality of this answer based on the provided context.

CONTEXT:
{context}

QUESTION:
{question}

PROPOSED ANSWER:
{answer}

Rate the answer on these criteria (respond with JSON):
{{
  "grounded": boolean (is the answer grounded in the context?),
  "complete": boolean (does it fully address the question?),
  "clarity": boolean (is it clear and understandable?),
  "quality_score": number (0-100)
}}

Only output the JSON object, no additional text."""
        )
        
        # Refinement prompt
        self.refinement_prompt = PromptTemplate(
            input_variables=["context", "question", "answer", "feedback"],
            template="""Improve this answer based on the feedback provided.

CONTEXT:
{context}

QUESTION:
{question}

CURRENT ANSWER:
{answer}

FEEDBACK:
{feedback}

Provide an improved answer that addresses the feedback while staying grounded in the context."""
        )
    
    def generate_answer(self, context: str, question: str) -> str:
        """Generate initial answer from context"""
        chain = LLMChain(llm=self.llm, prompt=self.generation_prompt)
        answer = chain.run(context=context, question=question)
        return answer.strip()
    
    def evaluate_answer(self, context: str, question: str, answer: str) -> Dict[str, Any]:
        """Evaluate answer quality"""
        chain = LLMChain(llm=self.llm, prompt=self.evaluation_prompt)
        evaluation = chain.run(context=context, question=question, answer=answer)
        
        try:
            result = json.loads(evaluation)
        except json.JSONDecodeError:
            # Fallback if JSON parsing fails
            result = {
                "grounded": True,
                "complete": True,
                "clarity": True,
                "quality_score": 75
            }
        
        return result
    
    def refine_answer(self, context: str, question: str, answer: str, feedback: str) -> str:
        """Refine answer based on evaluation feedback"""
        chain = LLMChain(llm=self.llm, prompt=self.refinement_prompt)
        refined = chain.run(
            context=context,
            question=question,
            answer=answer,
            feedback=feedback
        )
        return refined.strip()
    
    def process_with_reflection(
        self,
        context: str,
        question: str,
        max_iterations: int = 2
    ) -> Tuple[str, float, bool]:
        """
        Main agentic loop with reflection
        Returns: (final_answer, confidence_score, used_reflection)
        """
        if not settings.reflection_enabled:
            answer = self.generate_answer(context, question)
            return answer, 0.8, False
        
        # Generate initial answer
        answer = self.generate_answer(context, question)
        used_reflection = False
        
        # Iterative refinement
        for iteration in range(max_iterations):
            # Evaluate current answer
            evaluation = self.evaluate_answer(context, question, answer)
            quality_score = evaluation.get("quality_score", 0) / 100.0
            
            # Check if we need refinement
            if quality_score >= settings.quality_threshold:
                return answer, quality_score, used_reflection
            
            # Refine answer
            feedback = json.dumps(evaluation, indent=2)
            answer = self.refine_answer(context, question, answer, feedback)
            used_reflection = True
        
        # Final evaluation
        final_evaluation = self.evaluate_answer(context, question, answer)
        final_quality = final_evaluation.get("quality_score", 0) / 100.0
        
        return answer, final_quality, used_reflection
