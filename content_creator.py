# content_creator.py - Main content creation system

import os
import json
import subprocess
from datetime import datetime
from typing import Dict, Any, Optional
from prompts import PromptTemplates

class ContentCreator:
    """Generative AI Content Creation System"""
    
    def __init__(self, model: str = "llama2"):
        self.model = model
        self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Create output directories
        self.outputs_dir = "outputs"
        os.makedirs(self.outputs_dir, exist_ok=True)
        os.makedirs(f"{self.outputs_dir}/blog", exist_ok=True)
        os.makedirs(f"{self.outputs_dir}/social", exist_ok=True)
        os.makedirs(f"{self.outputs_dir}/email", exist_ok=True)
        os.makedirs(f"{self.outputs_dir}/ads", exist_ok=True)
        os.makedirs(f"{self.outputs_dir}/seo", exist_ok=True)
        
        print(f"✅ Content Creator initialized")
        print(f"📁 Session ID: {self.session_id}")
        print(f"🤖 Model: {self.model}")
    
    def create_content(self, content_type: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Create content based on type and parameters"""
        
        print(f"\n📝 Creating {content_type} content...")
        
        try:
            # Get system prompt based on content type
            role_map = {
                "blog_post": "blog_writer",
                "social_media": "social_media",
                "email_newsletter": "email_marketer",
                "ad_copy": "ad_copywriter",
                "seo_article": "seo_writer"
            }
            
            role = role_map.get(content_type, "blog_writer")
            system_prompt = PromptTemplates.get_system_prompt(role)
            
            # Get content template
            user_prompt = PromptTemplates.get_content_template(content_type, params)
            
            # Combine prompts
            full_prompt = f"""{system_prompt}

{user_prompt}

Please generate high-quality content following all requirements above.
"""
            
            print(f"   🤖 Generating with {self.model}...")
            
            # Call Ollama
            result = subprocess.run(
                ["ollama", "run", self.model, full_prompt],
                capture_output=True,
                text=True,
                timeout=120
            )
            
            if result.returncode != 0:
                return {
                    "success": False,
                    "error": result.stderr,
                    "content": None
                }
            
            content = result.stdout.strip()
            
            # Save to file
            file_path = self._save_content(content_type, params, content)
            
            return {
                "success": True,
                "content": content,
                "file_path": file_path,
                "type": content_type,
                "params": params,
                "timestamp": datetime.now().isoformat()
            }
            
        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "error": "Generation timed out (120 seconds)",
                "content": None
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "content": None
            }
    
    def _save_content(self, content_type: str, params: Dict[str, Any], content: str) -> str:
        """Save generated content to file"""
        
        # Generate filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        topic = params.get("topic", "content")[:30].replace(" ", "_")
        filename = f"{timestamp}_{topic}.md"
        
        # Determine subdirectory
        type_map = {
            "blog_post": "blog",
            "social_media": "social",
            "email_newsletter": "email",
            "ad_copy": "ads",
            "seo_article": "seo"
        }
        
        subdir = type_map.get(content_type, "general")
        filepath = os.path.join(self.outputs_dir, subdir, filename)
        
        # Create metadata
        metadata = {
            "type": content_type,
            "model": self.model,
            "timestamp": datetime.now().isoformat(),
            "parameters": params
        }
        
        # Save content with metadata
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(f"---\n")
            f.write(f"# {params.get('topic', 'Generated Content')}\n")
            f.write(f"\n**Type:** {content_type}\n")
            f.write(f"**Model:** {self.model}\n")
            f.write(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"\n---\n\n")
            f.write(content)
        
        print(f"   💾 Saved to: {filepath}")
        return filepath
    
    def create_multiple_variants(self, content_type: str, params: Dict[str, Any], 
                                  count: int = 3) -> list:
        """Create multiple variants of the same content"""
        
        results = []
        for i in range(count):
            print(f"\n--- Variant {i+1} of {count} ---")
            
            # Add variety to parameters
            variants_params = params.copy()
            if "tone" in variants_params:
                tones = ["professional", "casual", "enthusiastic", "authoritative", "friendly"]
                variants_params["tone"] = tones[i % len(tones)]
            
            result = self.create_content(content_type, variants_params)
            results.append(result)
        
        return results

def print_banner():
    """Print welcome banner"""
    print("=" * 70)
    print("  ✍️  TechSolutions AI Content Creation System")
    print("  Powered by Ollama - Generate Professional Content")
    print("=" * 70)
    print()

def print_content_types():
    """Print available content types"""
    print("\n📋 Available Content Types:")
    print("  1. Blog Post - Long-form articles")
    print("  2. Social Media - Posts for Twitter, LinkedIn, etc.")
    print("  3. Email Newsletter - Marketing emails")
    print("  4. Ad Copy - Advertising copy")
    print("  5. SEO Article - Search-optimized content")
    print()

def main():
    """Main interactive loop"""
    print_banner()
    
    # Check Ollama
    try:
        subprocess.run(["ollama", "--version"], capture_output=True, check=True)
        print("✅ Ollama is installed\n")
    except:
        print("❌ Ollama not found! Please install Ollama first.")
        return
    
    # Choose model
    print("Available models: llama2, mistral, phi, gemma")
    model = input("Choose model [llama2]: ").strip()
    if not model:
        model = "llama2"
    
    # Initialize content creator
    creator = ContentCreator(model=model)
    
    while True:
        print("\n" + "-" * 70)
        print_content_types()
        print("Commands: /quit, /variants, /help")
        print("-" * 70)
        
        choice = input("\n📝 Select content type (1-5): ").strip()
        
        if choice.lower() == '/quit':
            print("\n👋 Goodbye! Content saved in outputs/ folder")
            break
        
        elif choice.lower() == '/help':
            print("\nCommands:")
            print("  /quit    - Exit the system")
            print("  /variants - Create multiple variants")
            print("  /help    - Show this help")
            continue
        
        elif choice.lower() == '/variants':
            print("First, let's create a base content, then variants...")
            continue
        
        # Map choice to content type
        content_map = {
            "1": "blog_post",
            "2": "social_media",
            "3": "email_newsletter",
            "4": "ad_copy",
            "5": "seo_article"
        }
        
        content_type = content_map.get(choice)
        if not content_type:
            print("❌ Invalid choice. Please select 1-5")
            continue
        
        # Collect parameters based on content type
        params = {}
        
        print(f"\n📝 Creating {content_type.replace('_', ' ').title()}")
        print("-" * 50)
        
        # Common parameters
        topic = input("Topic/Subject: ").strip()
        params["topic"] = topic
        
        audience = input("Target audience (e.g., tech professionals, small business owners): ").strip()
        params["audience"] = audience if audience else "general business audience"
        
        tone = input("Tone (professional/casual/enthusiastic/authoritative): ").strip()
        params["tone"] = tone if tone else "professional and engaging"
        
        # Type-specific parameters
        if content_type == "blog_post":
            word_count = input("Word count range (e.g., 500-800): ").strip()
            params["word_count"] = word_count if word_count else "500-800"
        
        elif content_type == "social_media":
            platform = input("Platform (Twitter/LinkedIn/Instagram/Facebook): ").strip()
            params["platform"] = platform if platform else "Twitter"
            char_limit = input("Character limit: ").strip()
            params["char_limit"] = char_limit if char_limit else "280"
        
        elif content_type == "email_newsletter":
            email_type = input("Email type (newsletter/promotional/update/welcome): ").strip()
            params["email_type"] = email_type if email_type else "newsletter"
            subject = input("Subject line (or leave blank for AI-generated): ").strip()
            params["subject"] = subject if subject else f"Exciting Updates About {topic}"
        
        elif content_type == "ad_copy":
            product = input("Product/Service name: ").strip()
            params["product"] = product if product else topic
            platform = input("Platform (Facebook/Google/Instagram/Twitter): ").strip()
            params["platform"] = platform if platform else "Facebook"
            char_limit = input("Character limit: ").strip()
            params["char_limit"] = char_limit if char_limit else "150"
        
        elif content_type == "seo_article":
            keywords = input("Target keywords (comma-separated): ").strip()
            params["keywords"] = keywords if keywords else topic
            word_count = input("Word count: ").strip()
            params["word_count"] = word_count if word_count else "1000-1500"
        
        # Ask for variants
        variants = input("\nCreate multiple variants? (y/n): ").strip().lower()
        
        if variants == 'y':
            count = input("How many variants? (2-5): ").strip()
            count = int(count) if count.isdigit() else 3
            
            print(f"\n🚀 Generating {count} variants...")
            results = creator.create_multiple_variants(content_type, params, count)
            
            print("\n✅ Generation Complete!")
            for i, result in enumerate(results, 1):
                if result["success"]:
                    print(f"\n--- Variant {i} ---")
                    print(f"📁 Saved: {result['file_path']}")
                    print(f"📝 Preview: {result['content'][:200]}...")
                else:
                    print(f"\n--- Variant {i} Failed ---")
                    print(f"❌ Error: {result['error']}")
        else:
            # Create single content
            result = creator.create_content(content_type, params)
            
            if result["success"]:
                print("\n✅ Content Generated Successfully!")
                print(f"📁 Saved to: {result['file_path']}")
                print("\n" + "=" * 70)
                print("📝 CONTENT PREVIEW:")
                print("=" * 70)
                print(result["content"][:500])
                if len(result["content"]) > 500:
                    print("\n... (content truncated, see full file)")
                print("=" * 70)
            else:
                print(f"\n❌ Generation Failed: {result['error']}")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()