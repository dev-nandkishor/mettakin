from django.contrib.auth.models import AnonymousUser
from django.contrib.syndication.views import Feed
from django.urls import reverse
from django.utils.html import escape

from .models import Experience


class StoryFeed(Feed):
    title = "Mettakin"
    description = "New public meditation experiences on Mettakin."
    item_guid_is_permalink = False

    def link(self):
        return reverse("home")

    def items(self):
        # A reader can keep a copy, even after an author withdraws consent.
        return Experience.objects.visible_to(AnonymousUser()).order_by("-created_at", "-pk")[:50]

    def item_description(self, story):
        return escape(story.body[:200])

    def item_author_name(self, story):
        return story.author.username

    def item_pubdate(self, story):
        return story.created_at

    def item_guid(self, story):
        return str(story.pk)
