# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.contrib.auth.models import User
from django.db import models


class MapLayerCollection(models.Model):
    author = models.ForeignKey(
        User, null=True, blank=True, on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)


class MapLayer(models.Model):
    title = models.TextField()
    collection = models.ForeignKey(
        MapLayerCollection, on_delete=models.CASCADE)
