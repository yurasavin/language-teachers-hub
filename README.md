# Language Teachers Hub

A directory of independent language teachers. Visitors can filter teachers by language, compare hourly rates, and contact a teacher about lessons.

[Visit the directory](https://language-teachers-hub.pages.dev) · [Open Pages CMS](https://app.pagescms.org/github/yurasavin/language-teachers-hub/main)


## Edit teacher profiles

1. Open **Teachers** in Pages CMS. Select a teacher by name to edit their profile, or use **Add item** at the bottom of the teacher list to create one. To edit the founder’s profile, open **Featured coach**.
2. Choose the teaching languages and UTC offset. Under **Lesson fees**, enter a whole-number hourly rate and select a currency. Add a separate rate for each language if needed.
3. Use **Portrait** to upload a photo or select one from the media library. To replace an existing portrait, remove it from the field and select the new image.
4. Optionally enter a teacher's HTTPS website. A **Visit Website** button appears for that profile.
5. Select **Save**. When Cloudflare finishes building the site, open the public directory and check the updated profile.

## Preview locally

The build uses Python 3.9 or later and the Python standard library. From the repository root, run:

```sh
python3 build.py
python3 -m http.server 8000 --directory dist
```

Open [the local preview](http://localhost:8000). After editing the source files, rerun the build and refresh the page.

## Deploy with Cloudflare Pages

Cloudflare Pages builds and publishes the directory whenever a change reaches `main`. To set up another deployment, connect the GitHub repository to a Pages project and use these settings.

| Setting | Value |
| --- | --- |
| Production branch | `main` |
| Framework preset | None |
| Build command | `python3 build.py` |
| Build output directory | `dist` |
| Root directory | Repository root (leave blank) |

Connect Pages CMS to the same repository and branch. The `.pages.yml` file defines the editing forms and media directory. Invite editors from **Collaborators**. After the first deployment, open the project's `pages.dev` address and check navigation, language filters, and contact links.

For a standalone copy, build the site locally and upload the contents of `dist/` to a separate Pages project using **Direct Upload**. For automatic updates from Pages CMS, choose Git integration when creating the project.
