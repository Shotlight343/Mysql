import mysql.connector

DB_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "kilgore454!?",
    "database": "yt_stats",
}

TIERS = [
    (1000000, "Top performer"),
    (500000, "Strong"),
    (250000, "Moderate"),
    (0, "Low"),
]


def fetch_data():
    connection = mysql.connector.connect(**DB_CONFIG)
    cursor = connection.cursor(dictionary=True)
    cursor.execute(
        "SELECT v.VideoID AS video_id, v.`Video Name` AS name, "
        "v.`No. of Views` AS views, v.`No. of Likes` AS likes, "
        "c.CreatorsName AS creator "
        "FROM videos v LEFT JOIN creators c ON v.idCreators = c.idCreators"
    )
    rows = cursor.fetchall()
    cursor.close()
    connection.close()
    return rows


def tier_for(views):
    for threshold, label in TIERS:
        if views >= threshold:
            return label
    return "Low"


def prepare(rows):
    videos = []
    for r in rows:
        views = int(r["views"] or 0)
        likes = int(r["likes"] or 0)
        videos.append(
            {
                "name": r["name"],
                "creator": r["creator"] or "Unknown",
                "views": views,
                "likes": likes,
                "engagement": (likes / views * 100) if views else 0.0,
            }
        )
    total_views = sum(v["views"] for v in videos)
    avg_views = total_views / len(videos)
    avg_engagement = sum(v["engagement"] for v in videos) / len(videos)
    for v in videos:
        v["share"] = v["views"] / total_views * 100 if total_views else 0.0
        v["tier"] = tier_for(v["views"])
    return videos, total_views, avg_views, avg_engagement


def customer_behavior(videos, total_views, avg_views, avg_engagement):
    total_likes = sum(v["likes"] for v in videos)
    print("=" * 70)
    print("1.1 CUSTOMER BEHAVIOR")
    print("=" * 70)
    print(f"Videos analysed:          {len(videos)}")
    print(f"Total views:              {total_views:,}")
    print(f"Total likes:              {total_likes:,}")
    print(f"Average views per video:  {avg_views:,.0f}")
    print(f"Overall like rate:        {total_likes / total_views * 100:.2f}%")
    print(f"Average like rate:        {avg_engagement:.2f}%")
    print("\nVideos ranked by engagement (likes per 100 views):")
    for v in sorted(videos, key=lambda x: x["engagement"], reverse=True):
        print(f"  {v['engagement']:6.2f}%  {v['name']}")


def product_behavior(videos):
    print("\n" + "=" * 70)
    print("1.2 PRODUCT/SERVICE BEHAVIOR")
    print("=" * 70)
    print("Videos ranked by views:")
    for v in sorted(videos, key=lambda x: x["views"], reverse=True):
        print(f"  {v['views']:>10,}  {v['share']:5.1f}% of views  {v['tier']:<14}  {v['name']}")

    print("\nPerformance by creator:")
    by_creator = {}
    for v in videos:
        e = by_creator.setdefault(v["creator"], {"videos": 0, "views": 0, "likes": 0})
        e["videos"] += 1
        e["views"] += v["views"]
        e["likes"] += v["likes"]
    for name, e in sorted(by_creator.items(), key=lambda kv: kv[1]["views"], reverse=True):
        print(
            f"  {name:<20} videos: {e['videos']}  views: {e['views']:>10,}  "
            f"likes: {e['likes']:>8,}  avg views: {e['views'] / e['videos']:,.0f}"
        )

    best = max(videos, key=lambda x: x["views"])
    worst = min(videos, key=lambda x: x["views"])
    print(f"\nBest performer:  {best['name']} ({best['views']:,} views)")
    print(f"Weakest:         {worst['name']} ({worst['views']:,} views)")


def main():
    rows = fetch_data()
    if not rows:
        print("No rows found in the videos table.")
        return
    videos, total_views, avg_views, avg_engagement = prepare(rows)
    customer_behavior(videos, total_views, avg_views, avg_engagement)
    product_behavior(videos)


if __name__ == "__main__":
    main()