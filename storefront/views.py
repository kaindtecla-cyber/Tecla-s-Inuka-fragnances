from django.http import Http404
from django.shortcuts import render

CATEGORIES = {
    "perfumes": {
        "title": "Perfumes",
        "blurb": "Modern Me — Pink, Purple, Yellow, Lime ($15) · Message — Hope, Faith, Dream ($15) · Exclusive Rage ($20) · Rising King For Him & Signature Trios ($50)",
        "images": [
            "perfumes/modern-me-group.jpg",
            "perfumes/modern-me-boxes.jpg",
            "perfumes/modern-me-notes.jpg",
            "perfumes/ignite-billion-her.jpg",
            "perfumes/exclusive-parfum.jpg",
            "perfumes/rising-king-for-him.jpg",
            "perfumes/signature-trio.jpg",
        ],
    },
    "body-bath": {
        "title": "Body & Bath",
        "blurb": "Hand & Body Wash, Luxury Bath Salts ($8), Body Lotion ($10), Body & Hair Mist ($8), Sports Massage Oil ($10), Room Mist ($8), Relief Remedy Rub & more",
        "images": [
            "body-bath/luxury-bath-salts.jpg",
            "body-bath/bath-salts-info.jpg",
            "body-bath/billion-lady-deluxe-box.jpg",
            "body-bath/unstoppable-set.jpg",
            "body-bath/skin-combo-oils.jpg",
            "body-bath/sports-massage-oil.jpg",
            "body-bath/room-mist.jpg",
            "body-bath/reed-diffusers.jpg",
            "body-bath/luxury-lotion-tubes.jpg",
        ],
    },
    "hair-care": {
        "title": "Hair Care",
        "blurb": "INUKA Mohlolo Coffee Infused Hair Growth Oil & Natural Nourishing Hair Food and Styling Pomade — message for current prices.",
        "images": [
            "hair-care/mohlolo-oil-and-pomade.jpg",
            "hair-care/pomade-two-tubs.jpg",
            "hair-care/pomade-handheld.jpg",
        ],
    },
    "cosmetics": {
        "title": "Cosmetics",
        "blurb": "Metallic & colour nail polish, Signature Beauty Collection (foundation, powder, primer, lip liner), Matt & Satin Liquid Lipstick — message for current prices.",
        "images": [
            "cosmetics/signature-beauty-collection.jpg",
            "cosmetics/liquid-lipstick-range.jpg",
            "cosmetics/metallic-nail-polish-range.jpg",
        ],
    },
}


def home(request):
    return render(request, "storefront/home.html")


def category(request, slug):
    data = CATEGORIES.get(slug)
    if not data:
        raise Http404("Category not found")
    return render(request, "storefront/category.html", {"slug": slug, "category": data})
