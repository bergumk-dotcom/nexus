"""
Seed Data Script for Financial/Investment Platform
===================================================

This script generates realistic test data for all models in the platform.
It creates approximately 500 total rows distributed across all models.

Usage:
    python seed_data.py

Requirements:
    - MongoDB must be running and accessible
    - Environment variables must be set in backend/.env
    - Install dependencies: pip install -r requirements.txt

Data Distribution:
    - 50 Users
    - 100 AI Investments
    - 80 Market Trends
    - 30 Competitor Activities
    - 50 Partner Alignments
    - 70 Risks
    - 50 Social Mentions
    - 100 Notifications
    Total: ~530 records
"""

import asyncio
import random
from datetime import datetime, timedelta
from faker import Faker
from motor.motor_asyncio import AsyncIOMotorClient
from passlib.context import CryptContext
import sys
import os

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.settings import settings

# Initialize Faker and password context
fake = Faker()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# MongoDB connection
client = None
db = None


async def connect_db():
    """Connect to MongoDB"""
    global client, db
    client = AsyncIOMotorClient(settings.MONGODB_URI)
    db = client[settings.DATABASE_NAME]
    print(f"✓ Connected to MongoDB: {settings.DATABASE_NAME}")


async def close_db():
    """Close MongoDB connection"""
    if client:
        client.close()
        print("✓ Disconnected from MongoDB")


async def clear_collections():
    """Clear all collections before seeding"""
    collections = [
        "users",
        "ai_investments",
        "market_trends",
        "competitor_activities",
        "partner_alignments",
        "risks",
        "social_mentions",
        "notifications"
    ]
    
    for collection in collections:
        await db[collection].delete_many({})
        print(f"✓ Cleared collection: {collection}")


async def seed_users(count=50):
    """Generate user data"""
    print(f"\n📊 Generating {count} users...")
    
    users = []
    roles = ["user", "admin", "analyst", "manager"]
    role_weights = [0.7, 0.1, 0.15, 0.05]  # Most users are regular users
    
    # Create a default admin user
    admin_user = {
        "email": "admin@example.com",
        "full_name": "Admin User",
        "role": "admin",
        "role_id": None,
        "is_active": True,
        "scopes": ["read", "write", "admin"],
        "hashed_password": pwd_context.hash("admin123456"),
        "created_at": datetime.utcnow() - timedelta(days=365),
        "updated_at": datetime.utcnow()
    }
    users.append(admin_user)
    
    # Generate remaining users
    for i in range(count - 1):
        role = random.choices(roles, weights=role_weights)[0]
        scopes = ["read"]
        if role in ["admin", "manager"]:
            scopes.extend(["write", "admin"])
        elif role == "analyst":
            scopes.append("write")
        
        user = {
            "email": fake.unique.email(),
            "full_name": fake.name(),
            "role": role,
            "role_id": None,
            "is_active": random.choice([True, True, True, False]),  # 75% active
            "scopes": scopes,
            "hashed_password": pwd_context.hash("password123"),
            "created_at": fake.date_time_between(start_date="-2y", end_date="now"),
            "updated_at": fake.date_time_between(start_date="-30d", end_date="now")
        }
        users.append(user)
    
    result = await db.users.insert_many(users)
    print(f"✓ Created {len(result.inserted_ids)} users")
    return result.inserted_ids


async def seed_investments(count=100, user_ids=None):
    """Generate AI investment data"""
    print(f"\n📊 Generating {count} AI investments...")
    
    technologies = [
        "Machine Learning", "Natural Language Processing", "Computer Vision",
        "Robotics", "Deep Learning", "Neural Networks", "Reinforcement Learning",
        "Generative AI", "Edge AI", "AI Infrastructure", "AutoML", "MLOps",
        "Predictive Analytics", "AI Security", "Quantum AI"
    ]
    
    maturity_levels = ["Emerging", "Growth", "Mature", "Declining"]
    
    investments = []
    for i in range(count):
        investment = {
            "technology": random.choice(technologies),
            "investment_amount": round(random.uniform(50000, 5000000), 2),
            "roi": round(random.uniform(-15.0, 85.0), 2),
            "maturity_level": random.choice(maturity_levels),
            "timestamp": fake.date_time_between(start_date="-1y", end_date="now")
        }
        investments.append(investment)
    
    result = await db.ai_investments.insert_many(investments)
    print(f"✓ Created {len(result.inserted_ids)} AI investments")
    return result.inserted_ids


async def seed_market_trends(count=80):
    """Generate market trend data"""
    print(f"\n📊 Generating {count} market trends...")
    
    categories = [
        "AI Adoption", "Cloud Computing", "Cybersecurity", "Data Analytics",
        "IoT", "Blockchain", "5G Technology", "Quantum Computing",
        "Edge Computing", "DevOps", "API Economy", "Digital Transformation"
    ]
    
    trends = []
    for i in range(count):
        trend = {
            "category": random.choice(categories),
            "value": round(random.uniform(1000, 100000), 2),
            "change": round(random.uniform(-25.0, 45.0), 2),
            "timestamp": fake.date_time_between(start_date="-6m", end_date="now")
        }
        trends.append(trend)
    
    result = await db.market_trends.insert_many(trends)
    print(f"✓ Created {len(result.inserted_ids)} market trends")
    return result.inserted_ids


async def seed_competitor_activities(count=30):
    """Generate competitor activity data"""
    print(f"\n📊 Generating {count} competitor activities...")
    
    competitors = [
        "TechCorp", "InnovateLabs", "FutureSoft", "DataDynamics", "CloudFirst",
        "AIVentures", "QuantumLeap", "CyberShield", "SmartSystems", "NextGen Tech"
    ]
    
    actions = [
        "Launched new AI product", "Acquired startup", "Raised Series B funding",
        "Expanded to new market", "Released API platform", "Announced partnership",
        "Opened new office", "Hired key executive", "Filed patent", "Rebranded company"
    ]
    
    impacts = ["High", "Medium", "Low"]
    
    activities = []
    for i in range(count):
        activity = {
            "name": random.choice(competitors),
            "action": random.choice(actions),
            "impact": random.choice(impacts),
            "date": fake.date_between(start_date="-1y", end_date="today").isoformat()
        }
        activities.append(activity)
    
    result = await db.competitor_activities.insert_many(activities)
    print(f"✓ Created {len(result.inserted_ids)} competitor activities")
    return result.inserted_ids


async def seed_partner_alignments(count=50):
    """Generate partner alignment data"""
    print(f"\n📊 Generating {count} partner alignments...")
    
    partners = [
        "Microsoft Azure", "AWS", "Google Cloud", "IBM Watson", "Oracle",
        "SAP", "Salesforce", "Adobe", "Cisco", "Intel", "NVIDIA",
        "Accenture", "Deloitte", "PwC", "McKinsey", "Boston Consulting"
    ]
    
    engagement_levels = ["high", "medium", "low"]
    
    alignments = []
    for i in range(count):
        alignment = {
            "partner_name": random.choice(partners),
            "satisfaction_score": random.randint(60, 100),
            "alignment_score": random.randint(55, 100),
            "engagement_level": random.choice(engagement_levels),
            "last_updated": fake.date_time_between(start_date="-3m", end_date="now")
        }
        alignments.append(alignment)
    
    result = await db.partner_alignments.insert_many(alignments)
    print(f"✓ Created {len(result.inserted_ids)} partner alignments")
    return result.inserted_ids


async def seed_risks(count=70):
    """Generate risk data"""
    print(f"\n📊 Generating {count} risks...")
    
    severities = ["critical", "high", "medium", "low"]
    statuses = ["open", "investigating", "mitigating", "in-progress", "resolved", "false_positive"]
    
    categories = [
        "Security", "Compliance", "Financial", "Operational", "Strategic",
        "Reputational", "Technology", "Legal", "Market", "Environmental"
    ]
    
    risk_titles = [
        "Data breach vulnerability detected",
        "Regulatory compliance gap identified",
        "Budget overrun in Q{quarter}",
        "System downtime risk",
        "Market volatility impact",
        "Third-party vendor risk",
        "Cybersecurity threat detected",
        "Contract renewal at risk",
        "Resource capacity constraint",
        "Technology obsolescence risk",
        "Supply chain disruption",
        "Intellectual property exposure",
        "Customer churn increase",
        "Competitive threat emerging",
        "Infrastructure scalability issue"
    ]
    
    risks = []
    for i in range(count):
        title_template = random.choice(risk_titles)
        title = title_template.format(quarter=random.choice(["1", "2", "3", "4"]))
        
        risk = {
            "title": title,
            "description": fake.paragraph(nb_sentences=3),
            "severity": random.choice(severities),
            "category": random.choice(categories),
            "status": random.choice(statuses),
            "timestamp": fake.date_time_between(start_date="-6m", end_date="now")
        }
        risks.append(risk)
    
    result = await db.risks.insert_many(risks)
    print(f"✓ Created {len(result.inserted_ids)} risks")
    return result.inserted_ids


async def seed_social_mentions(count=50):
    """Generate social media mention data"""
    print(f"\n📊 Generating {count} social mentions...")
    
    platforms = ["twitter", "linkedin", "reddit", "news"]
    sentiments = ["positive", "negative", "neutral"]
    
    topics = [
        "AI innovation", "product launch", "company culture", "industry trends",
        "technology breakthrough", "customer success", "partnership announcement",
        "market analysis", "thought leadership", "company milestone"
    ]
    
    mentions = []
    for i in range(count):
        platform = random.choice(platforms)
        sentiment = random.choice(sentiments)
        topic = random.choice(topics)
        
        # Generate platform-appropriate content
        if platform == "twitter":
            content = f"{fake.sentence(nb_words=12)} #{topic.replace(' ', '')} #AI #Tech"
        elif platform == "linkedin":
            content = fake.paragraph(nb_sentences=2)
        elif platform == "reddit":
            content = f"r/technology: {fake.sentence(nb_words=15)}"
        else:  # news
            content = fake.sentence(nb_words=20)
        
        mention = {
            "platform": platform,
            "content": content[:280],  # Limit length
            "author": fake.user_name() if platform != "news" else fake.company(),
            "sentiment": sentiment,
            "is_influencer": random.choice([True, False, False, False]),  # 25% influencers
            "timestamp": fake.date_time_between(start_date="-30d", end_date="now")
        }
        mentions.append(mention)
    
    result = await db.social_mentions.insert_many(mentions)
    print(f"✓ Created {len(result.inserted_ids)} social mentions")
    return result.inserted_ids


async def seed_notifications(count=100, user_ids=None):
    """Generate notification data"""
    print(f"\n📊 Generating {count} notifications...")
    
    notification_types = ["risk_alert", "partner_update", "investment_opportunity", "system_alert"]
    severities = ["info", "warning", "critical"]
    
    templates = {
        "risk_alert": [
            ("Critical Risk Detected", "A critical risk has been identified in {category}. Immediate attention required."),
            ("Risk Status Update", "Risk #{id} has been updated to {status} status."),
            ("New Risk Identified", "A new {severity} risk has been added to your portfolio.")
        ],
        "partner_update": [
            ("Partner Alignment Change", "{partner} alignment score has changed by {change}%."),
            ("New Partner Onboarded", "Welcome {partner} to the partner network."),
            ("Partner Review Due", "Quarterly review for {partner} is due this week.")
        ],
        "investment_opportunity": [
            ("New Investment Opportunity", "High ROI opportunity in {technology} with projected {roi}% return."),
            ("Investment Milestone", "Your {technology} investment has reached a key milestone."),
            ("Market Alert", "Favorable market conditions detected for {technology} investments.")
        ],
        "system_alert": [
            ("System Maintenance", "Scheduled maintenance on {date}. Expected downtime: {hours} hours."),
            ("Security Update", "Important security update available. Please review."),
            ("Feature Release", "New features have been deployed to the platform.")
        ]
    }
    
    notifications = []
    for i in range(count):
        notif_type = random.choice(notification_types)
        severity = random.choice(severities)
        title_template, body_template = random.choice(templates[notif_type])
        
        # Fill in template variables
        title = title_template.format(
            category=random.choice(["Security", "Compliance", "Financial"]),
            id=random.randint(1000, 9999),
            status=random.choice(["investigating", "resolved"]),
            severity=random.choice(["high", "medium"]),
            partner=fake.company(),
            change=random.randint(-15, 25),
            technology=random.choice(["Machine Learning", "AI Infrastructure", "Computer Vision"]),
            roi=random.randint(15, 75),
            date=fake.date_between(start_date="today", end_date="+30d").isoformat(),
            hours=random.randint(1, 4)
        )
        
        body = body_template.format(
            category=random.choice(["Security", "Compliance", "Financial"]),
            id=random.randint(1000, 9999),
            status=random.choice(["investigating", "resolved"]),
            severity=random.choice(["high", "medium"]),
            partner=fake.company(),
            change=random.randint(-15, 25),
            technology=random.choice(["Machine Learning", "AI Infrastructure", "Computer Vision"]),
            roi=random.randint(15, 75),
            date=fake.date_between(start_date="today", end_date="+30d").isoformat(),
            hours=random.randint(1, 4)
        )
        
        created_at = fake.date_time_between(start_date="-30d", end_date="now")
        read_at = None
        if random.random() > 0.4:  # 60% read
            read_at = fake.date_time_between(start_date=created_at, end_date="now")
        
        notification = {
            "type": notif_type,
            "title": title,
            "body": body,
            "severity": severity,
            "read_at": read_at,
            "created_at": created_at
        }
        notifications.append(notification)
    
    result = await db.notifications.insert_many(notifications)
    print(f"✓ Created {len(result.inserted_ids)} notifications")
    return result.inserted_ids


async def main():
    """Main function to seed all data"""
    print("=" * 60)
    print("Financial/Investment Platform - Data Seeding Script")
    print("=" * 60)
    
    try:
        # Connect to database
        await connect_db()
        
        # Clear existing data
        print("\n🗑️  Clearing existing data...")
        await clear_collections()
        
        # Seed all collections
        print("\n🌱 Seeding database with test data...")
        
        user_ids = await seed_users(50)
        investment_ids = await seed_investments(100, user_ids)
        market_trend_ids = await seed_market_trends(80)
        competitor_ids = await seed_competitor_activities(30)
        partner_ids = await seed_partner_alignments(50)
        risk_ids = await seed_risks(70)
        social_ids = await seed_social_mentions(50)
        notification_ids = await seed_notifications(100, user_ids)
        
        # Summary
        print("\n" + "=" * 60)
        print("✅ Database seeding completed successfully!")
        print("=" * 60)
        print(f"Total records created: ~530")
        print(f"  • Users: 50")
        print(f"  • AI Investments: 100")
        print(f"  • Market Trends: 80")
        print(f"  • Competitor Activities: 30")
        print(f"  • Partner Alignments: 50")
        print(f"  • Risks: 70")
        print(f"  • Social Mentions: 50")
        print(f"  • Notifications: 100")
        print("\n📝 Default admin credentials:")
        print("   Email: admin@example.com")
        print("   Password: admin123456")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ Error during seeding: {str(e)}")
        raise
    finally:
        await close_db()


if __name__ == "__main__":
    asyncio.run(main())