from django.utils.timezone import now
from core.models import Keyword, ContentItem, Flag
from .matcher import calculate_score
from datetime import datetime

def should_create_flag(existing_flag, content):
    if not existing_flag:
        return True

    if existing_flag.status == 'irrelevant':
        # Only show again if content updated AFTER review
        if existing_flag.last_reviewed_at and content.last_updated > existing_flag.last_reviewed_at:
            return True
        return False

    return False


def run_scan(contents):
    keywords = Keyword.objects.all()

    for content in contents:
       
        content['last_updated'] = datetime.fromisoformat(
            content['last_updated'].replace("Z", "+00:00")
        )

        content_obj, _ = ContentItem.objects.update_or_create(
            title=content['title'],
            defaults=content
        )

        for keyword in keywords:
            score = calculate_score(keyword.name, content_obj)

            if score == 0:
                continue

            existing_flag = Flag.objects.filter(
                keyword=keyword,
                content_item=content_obj
            ).first()

            if not should_create_flag(existing_flag, content_obj):
                continue

            Flag.objects.update_or_create(
                keyword=keyword,
                content_item=content_obj,
                defaults={
                    'score': score,
                    'status': 'pending'
                }
            )