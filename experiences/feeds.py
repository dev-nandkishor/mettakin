import re

from django.contrib.auth.models import AnonymousUser
from django.contrib.syndication.views import Feed
from django.urls import reverse
from django.utils.html import escape

from .models import Experience

EXCERPT_LENGTH = 200

# XML 1.0 cannot represent these characters, even when escaped.
NON_XML_CHARS = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]")


class StoryFeed(Feed):
    title = "Mettakin"
    description = "New public meditation experiences on Mettakin."
    item_guid_is_permalink = False

    def link(self):
        return reverse("home")

    def items(self):
        # A reader can keep a copy, even after an author withdraws consent.
        return Experience.objects.visible_to(AnonymousUser()).order_by("-created_at", "-pk")[:50]

    def item_title(self, story):
        return escape(NON_XML_CHARS.sub("", story.title))

    def item_description(self, story):
        body = NON_XML_CHARS.sub("", story.body)
        if len(body) > EXCERPT_LENGTH:
            body = body[: EXCERPT_LENGTH - 1] + "…"
        return escape(body)

    def item_author_name(self, story):
        return story.author.username

    def item_pubdate(self, story):
        return story.created_at

    def item_guid(self, story):
        return str(story.pk)
