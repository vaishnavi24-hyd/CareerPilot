import requests


INDIAN_KEYWORDS = [

    "india",
    "bangalore",
    "hyderabad",
    "pune",
    "mumbai",
    "delhi",
    "chennai",
    "remote"

]


ROLE_KEYWORDS = {

    "AI Engineer": [
        "ai",
        "machine learning",
        "ml",
        "llm",
        "python"
    ],

    "Machine Learning Engineer": [
        "machine learning",
        "ml",
        "data science",
        "ai"
    ],

    "Backend Developer": [
        "backend",
        "python",
        "fastapi",
        "node"
    ],

    "Frontend Developer": [
        "frontend",
        "react",
        "next",
        "javascript"
    ],

    "Data Scientist": [
        "data",
        "analytics",
        "machine learning",
        "python"
    ]
}


def fetch_real_jobs(
    target_role
):

    url = "https://remoteok.com/api"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(
        url,
        headers=headers
    )

    jobs = response.json()

    formatted_jobs = []

    role_terms = ROLE_KEYWORDS.get(
        target_role,
        []
    )

    for job in jobs[1:]:

        position = str(
            job.get(
                "position",
                ""
            )
        ).lower()

        location = str(
            job.get(
                "location",
                ""
            )
        ).lower()

        tags = [
            tag.lower()
            for tag in job.get(
                "tags",
                []
            )
        ]

        # ROLE MATCH

        role_match = any(

            keyword in position

            or

            keyword in " ".join(tags)

            for keyword in role_terms

        )

        # INDIA MATCH

        india_match = any(

            keyword in location

            for keyword in INDIAN_KEYWORDS

        )

        # ALLOW REMOTE AI JOBS TOO

        if role_match:

            formatted_jobs.append({

                "id":
                job.get("id"),

                "position":
                job.get("position"),

                "company":
                job.get("company"),

                "location":
                job.get("location"),

                "salary":
                job.get("salary_min"),

                "tags":
                job.get("tags"),

                "apply_link":
                job.get("url")
            })

    return formatted_jobs[:20]