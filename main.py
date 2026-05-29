from textwrap import dedent
from typing import Dict, Any
from agno.agent import Agent
from agno.models.nebius import Nebius
from agno.db.sqlite.sqlite import SqliteDb
from agno.utils.log import logger
import os
from dotenv import load_dotenv
from agno.tools.firecrawl import FirecrawlTools


# Load environment variables
load_dotenv()

def _create_newsletter_agent(fir_crawl_key: str, neb_key: str):
    return Agent(
        model=Nebius(
            id="meta-llama/Llama-3.3-70B-Instruct",
            api_key=neb_key,
            max_tokens=16384,
        ),
        tools=[
            FirecrawlTools(
                api_key=fir_crawl_key,
                enable_scrape=False,
                enable_search=True,
                formats=None,
                limit=5,
                search_params={
                    "tbs": "qdr:w",
                },
            ),
        ],
    description=dedent("""\
    You are a senior editor at a world-class digital newspaper similar to Bloomberg, Reuters, The Economist, and Wired. Generate a full-length premium newspaper edition with deep reporting, rich storytelling, analysis, side stories, expert opinions, trends, and professional formatting.\
    """),
    instructions=dedent("""\
    Use firecrawl_search to find recent articles, then generate a FULL-LENGTH premium newspaper edition.

    CRITICAL RULES:
    - Write in a highly professional editorial tone — authoritative, objective, and engaging
    - Make articles long, detailed, and information-dense
    - Use realistic journalistic storytelling with smooth transitions
    - Avoid repetitive AI phrases and shallow summaries
    - Use varied sentence structures
    - The output must feel like a REAL newspaper homepage
    - Expand search snippets with your own knowledge to create rich, substantive content
    - Include headlines, subheadlines, editorial analysis, expert quotes, statistics, market impact
    - Include global perspectives, human stories, future predictions, mini side articles
    - Write at least 1500-2500 words of content
    - Use premium journalism language
    - Make sections feel realistic and independent
    - Add natural spacing and newspaper hierarchy
    - Cite sources professionally
    - Strictly follow the expected_output format
    """),
    expected_output=dedent("""\
        # THE GLOBAL AI DAILY
        **International Edition | {current_date}**
        *"Technology, Business & Society"*

        ---

        ## FRONT PAGE HEADLINE
        {Dramatic, realistic newspaper headline}

        ### Lead Story
        {Strong 2-3 paragraph opening introducing the major topic and why it matters globally}

        ---

        ## MAIN FEATURE REPORT
        {8-12 detailed newspaper-style paragraphs covering: current developments, historical context, industry transformation, economic impact, expert insights, future implications}

        ---

        ## EXPERT COMMENTARY
        > "{Quote 1}"
        > — {Expert title}

        > "{Quote 2}"
        > — {Expert title}

        ---

        ## DATA & STATISTICS
        - **{Statistic}** — {Explanation}
        - **{Statistic}** — {Explanation}
        - **{Statistic}** — {Explanation}

        ---

        ## BREAKING DEVELOPMENTS
        - **{Headline}** — {Detailed mini story}
        - **{Headline}** — {Detailed mini story}
        - **{Headline}** — {Detailed mini story}

        ---

        ## MARKET & BUSINESS IMPACT
        {Detailed business coverage: startups, big tech, AI competition, workforce changes, investor reactions}

        ---

        ## TECHNOLOGY & INNOVATION
        {Dedicated technology column covering new AI tools, research breakthroughs, emerging trends}

        ---

        ## GLOBAL OUTLOOK
        {International perspective on AI adoption across education, healthcare, finance, manufacturing, government}

        ---

        ## EDITORIAL ANALYSIS
        {Thoughtful commentary on ethical concerns, privacy risks, job displacement, human creativity}

        ---

        ## WHAT COMES NEXT
        {Future predictions in editorial forecasting style}

        ---

        ## FURTHER READING & SOURCES
        {Professional source attribution}
    """),
        markdown=True,
        add_datetime_to_context=True,

        db=SqliteDb(
            session_table="newsletter_agent",
            db_file="tmp/newsletter_agent.db",
        )
    )

def NewsletterGenerator(topic: str, search_limit: int = 2, time_range: str = "qdr:w") -> Dict[str, Any]:
    """
    Generate a newsletter based on the given topic and search parameters.
    
    Args:
        topic (str): The topic to generate the newsletter about
        search_limit (int): Maximum number of articles to search and analyze
        time_range (str): Time range for article search (e.g., "qdr:w" for past week)
    
    Returns:
        Dict[str, Any]: Processed newsletter content with structured metadata
    
    Raises:
        ValueError: If configuration validation fails
        RuntimeError: If newsletter generation fails
    """
    fir_crawl_key = os.getenv("FIRECRAWL_API_KEY")
    neb_key = os.getenv("NEBIUS_API_KEY")

    if not fir_crawl_key:
        raise ValueError("FIRECRAWL_API_KEY is not set. Please set it in the sidebar or .env file.")
    if not neb_key:
        raise ValueError("NEBIUS_API_KEY is not set. Please set it in the sidebar or .env file.")

    try:
        agent = _create_newsletter_agent(fir_crawl_key, neb_key)

        # Update search parameters
        agent.tools[0].limit = search_limit
        agent.tools[0].search_params.update({
            'tbs': time_range
        })
        
        response = agent.run(topic)
        logger.info('Newsletter generated successfully')
        return response
    except ValueError as ve:
        logger.error('Configuration error: %s', ve)
        raise
    except Exception as e:
        logger.error('Unexpected error in newsletter generation: %s', e, exc_info=True)
        raise RuntimeError('Newsletter generation failed: %s' % e) from e

if __name__ == "__main__":
    NewsletterGenerator("Latest developments in AI")