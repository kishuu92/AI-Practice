"""
LLM Chat Roles:
- SYSTEM ROLE (control behavior)
- USER (default behavior)
- ASSISTANT ROLE (conversation memory)

OUTPUT CONTROL (structured style)

TEMPERATURE EFFECT (random vs deterministic)

TOKEN USAGE (cost awareness)

"""

from openai import OpenAI

client = OpenAI(api_key="<API_KEY>")


# -------------------------------
# 1. BASIC (only user)
# -------------------------------
def basic_example():
    """
    No system role → default behavior
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": "Capital of India?"}
        ]
    )
    print("Basic:", response.choices[0].message.content)
    """
    Basic: The capital of India is New Delhi.
    """


# -------------------------------
# 2. SYSTEM ROLE (control behavior)
# -------------------------------
def system_role_example():
    """
    system → controls HOW model behaves
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Answer in one word only."},
            {"role": "user", "content": "Capital of India?"}
        ]
    )
    print("System Role:", response.choices[0].message.content)
    """
    System Role: Delhi
    """


# -------------------------------
# 3. ASSISTANT ROLE (conversation memory)
# -------------------------------
def assistant_role_example():
    """
    assistant → simulate previous response
    Useful for:
    - chat history
    - follow-up questions
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": "Tell me about India"},
            {"role": "assistant", "content": "India is a country in Asia."},
            {"role": "user", "content": "What is its capital?"}
        ]
    )
    print("Assistant Role:", response.choices[0].message.content)
    """
    Assistant Role: The capital of India is New Delhi. 
    New Delhi is part of the larger National Capital Territory of Delhi (NCT) 
    and serves as the seat of the Indian government. 
    It is known for its historical landmarks, governmental buildings, and cultural institutions.
    """


# -------------------------------
# 4. OUTPUT CONTROL (structured style)
# -------------------------------
def structured_output_example():
    """
    Force structured output (important for backend APIs)
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Return output in JSON format"},
            {"role": "user", "content": "Give capital and population of India"}
        ]
    )
    print("Structured Output:", response.choices[0].message.content)
    """
    Structured Output: ```json
    {
      "capital": "New Delhi",
      "population": 1393409038
    }
    ```
    """


# -------------------------------
# 5. TEMPERATURE EFFECT (random vs deterministic)
# -------------------------------
def temperature_example():
    """
    temperature:
    - 0 → deterministic (same answer)
    - high → creative / random
    """
    for temp in [0, 0.7]:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": "Suggest a startup idea"}
            ],
            temperature=temp
        )
        print(f"Temp {temp}:", response.choices[0].message.content)
        """
        Temp 0: **Startup Idea: Eco-Friendly Packaging Solutions**

        **Overview:**
        With the increasing awareness of environmental issues and the push for sustainability, an eco-friendly packaging startup can cater to businesses looking to reduce their carbon footprint. This startup would focus on creating biodegradable, compostable, and reusable packaging solutions for various industries, including food, e-commerce, and retail.

        **Key Features:**

        1. **Biodegradable Materials:** Develop packaging made from plant-based materials, such as cornstarch, mushroom mycelium, or seaweed, that decompose naturally.

        2. **Customizable Designs:** Offer businesses the ability to customize packaging designs to align with their branding while ensuring that the materials remain eco-friendly.

        3. **Subscription Model:** Implement a subscription service for businesses that need regular packaging supplies, providing convenience and ensuring they always have sustainable options on hand.

        4. **Recycling Program:** Create a program that encourages customers to return used packaging for recycling or repurposing, incentivizing them with discounts or credits.

        5. **Educational Resources:** Provide resources and workshops for businesses on the importance of sustainable packaging and how to transition from traditional materials.

        6. **Partnerships:** Collaborate with local businesses, environmental organizations, and universities to promote sustainability initiatives and research.

        **Market Potential:**
        The global sustainable packaging market is rapidly growing, driven by consumer demand for environmentally friendly products. Targeting small to medium-sized businesses that are looking to enhance their sustainability efforts can create a strong customer base.

        **Revenue Streams:**
        - Direct sales of packaging products
        - Subscription services for regular customers
        - Consulting services for businesses looking to transition to sustainable packaging
        - Partnerships and sponsorships with eco-conscious brands

        **Impact:**
        This startup not only addresses a pressing environmental issue but also helps businesses meet consumer demand for sustainable practices, creating a win-win situation for the planet and the economy.
        

        
        Temp 0.7: Sure! Here’s a startup idea that focuses on sustainability and personalized experiences:

        ### Startup Idea: Eco-Friendly Subscription Box for Personalized Sustainable Living

        **Concept:**
        Create a subscription box service that curates eco-friendly products tailored to individual preferences and lifestyles. Each box would contain sustainable alternatives to everyday items, promoting a zero-waste lifestyle while educating subscribers about sustainability.

        **Key Features:**

        1. **Personalized Survey:**
           - Upon subscribing, users complete a detailed survey about their lifestyle, preferences, and sustainability goals (e.g., reducing plastic use, vegan products, eco-friendly cleaning supplies).

        2. **Curated Boxes:**
           - Each month, subscribers receive a box with 5-7 products that align with their preferences. Items could include reusable household goods, organic food items, biodegradable personal care products, and educational materials on sustainability practices.

        3. **Community Engagement:**
           - Build a community platform where subscribers can share their experiences, tips, and challenges in adopting a sustainable lifestyle. This can include forums, social media groups, and local meet-ups.

        4. **Educational Content:**
           - Include a monthly newsletter or digital magazine with articles on sustainability, DIY tips, and interviews with eco-conscious brands and influencers.

        5. **Partnerships:**
           - Collaborate with local artisans and sustainable brands to feature their products, helping them reach a wider audience while supporting small businesses.

        6. **Gamification:**
           - Implement a rewards program where subscribers earn points for recycling, sharing their experiences on social media, or referring friends, which can be redeemed for discounts or exclusive products.

        7. **Impact Tracking:**
           - Provide subscribers with a way to track their carbon footprint reduction and waste savings through their choices, creating a tangible sense of impact.

        **Market Potential:**
        With growing awareness around environmental issues, consumers are increasingly seeking sustainable options in their daily lives. A personalized approach not only enhances user experience but also fosters loyalty and long-term engagement.

        **Revenue Model:**
        - Subscription fees for monthly boxes.
        - Affiliate partnerships with eco-friendly brands.
        - Sponsored content and collaborations within the community platform.

        This startup could cater to a diverse audience, from environmentally conscious consumers to those beginning their sustainability journey, creating a positive impact while building a strong community around sustainable living.

        """


# -------------------------------
# 6. TOKEN USAGE (cost awareness)
# -------------------------------
def usage_example():
    """
    Important for production (cost tracking)
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": "Explain microservices in 1 line"}
        ]
    )

    print("Answer:", response.choices[0].message.content)
    print("Tokens used:", response.usage.total_tokens)
    """
    Answer: Microservices are an architectural style that structures applications as a collection of loosely coupled, independently deployable services, each focused on specific business functionalities.
    Tokens used: 42
    """


# -------------------------------
# RUN ALL
# -------------------------------
if __name__ == "__main__":
    basic_example()
    system_role_example()
    assistant_role_example()
    structured_output_example()
    temperature_example()
    usage_example()