# prompts.py - Prompt templates for different content types

import json
from typing import Dict, Any

class PromptTemplates:
    """Collection of prompt templates for different content types"""
    
    # System prompts for different roles
    SYSTEM_PROMPTS = {
        "blog_writer": """You are a professional blog writer specializing in technology and business content.
        Your writing style is engaging, informative, and accessible. You use a conversational tone
        while maintaining professionalism. You include relevant examples and practical insights.""",
        
        "social_media": """You are a social media content creator. Your style is concise, engaging,
        and optimized for platforms like Twitter, LinkedIn, and Instagram. You use emojis appropriately
        and include relevant hashtags.""",
        
        "email_marketer": """You are an email marketing specialist. Your writing is persuasive,
        personal, and action-oriented. You create compelling subject lines and clear CTAs
        (Calls to Action).""",
        
        "ad_copywriter": """You are an advertising copywriter. Your style is punchy, persuasive,
        and conversion-focused. You create headlines that grab attention and copy that drives action.""",
        
        "seo_writer": """You are an SEO content writer. Your style is informative, keyword-optimized,
        and structured for search engines while remaining readable and valuable for humans."""
    }
    
    # Content templates
    CONTENT_TEMPLATES = {
        "blog_post": """
        Topic: {topic}
        Target Audience: {audience}
        Tone: {tone}
        Word Count: {word_count}
        
        Requirements:
        - Include an engaging title
        - Start with a hook
        - Use subheadings for sections
        - Include practical examples
        - End with a conclusion and call to action
        - Add a meta description
        
        Blog Post:
        """,
        
        "social_media": """
        Platform: {platform}
        Topic: {topic}
        Tone: {tone}
        Character Limit: {char_limit}
        
        Requirements:
        - {platform} optimized content
        - Include 3-5 relevant hashtags
        - Add emojis where appropriate
        - Include a clear message
        
        Social Media Content:
        """,
        
        "email_newsletter": """
        Email Type: {email_type}
        Subject: {subject}
        Target Audience: {audience}
        Tone: {tone}
        
        Requirements:
        - Compelling subject line
        - Personalized greeting
        - Main message (2-3 paragraphs)
        - Clear call to action
        - Professional signature
        
        Email Content:
        """,
        
        "ad_copy": """
        Product/Service: {product}
        Platform: {platform}
        Target Audience: {audience}
        Tone: {tone}
        
        Requirements:
        - Attention-grabbing headline
        - Key benefits (3-4 points)
        - Social proof element
        - Clear call to action
        - Character count: {char_limit}
        
        Ad Copy:
        """,
        
        "seo_article": """
        Topic: {topic}
        Target Keywords: {keywords}
        Word Count: {word_count}
        Audience: {audience}
        
        Requirements:
        - SEO-optimized title with keyword
        - Meta description (150-160 chars)
        - URL slug suggestion
        - H1, H2, H3 structure
        - Keyword density 1-2%
        - Internal linking suggestions
        - Readable for {audience}
        
        SEO Article:
        """
    }
    
    @classmethod
    def get_system_prompt(cls, role: str) -> str:
        """Get system prompt for specific role"""
        return cls.SYSTEM_PROMPTS.get(role, cls.SYSTEM_PROMPTS["blog_writer"])
    
    @classmethod
    def get_content_template(cls, content_type: str, params: Dict[str, Any]) -> str:
        """Get formatted content template"""
        template = cls.CONTENT_TEMPLATES.get(content_type)
        if not template:
            raise ValueError(f"Unknown content type: {content_type}")
        
        # Set defaults
        defaults = {
            "char_limit": "280",
            "word_count": "500-800",
            "tone": "professional and engaging",
            "audience": "general business audience",
            "platform": "Twitter"
        }
        
        # Merge defaults with provided params
        for key, value in defaults.items():
            if key not in params:
                params[key] = value
        
        return template.format(**params)
    
    @classmethod
    def get_all_content_types(cls) -> list:
        """Get list of available content types"""
        return list(cls.CONTENT_TEMPLATES.keys())