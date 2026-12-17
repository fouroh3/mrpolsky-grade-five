# Editorial Image Placement & Visual Composition

Standing rule for all images in instructional content, on every site (Grade 5, Grade 6, Grade 8). Written by Daniel on 2026-12-16 and recorded here word for word. The illustrated guide that goes with it is [`docs/Editorial-Image-Placement-Guide.pdf`](docs/Editorial-Image-Placement-Guide.pdf). Use the guide as the standard when judging each placement.

---

Use the attached illustrated guide as a permanent addition to our website’s shared design system and visual quality standards.

## Design Philosophy

I want the placement of images within instructional content to reflect the sophistication of a professionally designed magazine, premium illustrated textbook or high-quality educational publication.

Images should complement and enhance the content, not overpower it, unnecessarily extend the page or disrupt its visual balance.

Every image should look as though it belongs exactly where it has been placed. I do not want images to look like they have been blindly inserted into a generic template.

## Scope

These standards apply exclusively to images embedded within the main instructional content rail.

They DO NOT apply to:

* Hero images and unit banners
* Page titles, headings and headers
* Navigation elements and logos
* Lesson thumbnails and resource cards
* Social sharing images
* Interactive learning tools and simulations

These existing components must retain their established design standards. This is not a request to redesign the website.

## Composition and Alignment

* Treat an image and its caption as a single compositional unit.
* When placed alongside text, the combined height of the image and caption should generally correspond to the height of the accompanying text.
* Maintain intentional alignment, comfortable padding, consistent spacing and balanced visual weight.
* Avoid awkward empty spaces, oversized images and excessively narrow text columns.
* Preserve natural image proportions.
* Never stretch images, crop meaningful instructional details or add unnecessary text simply to achieve equal heights.
* Images may be placed on either side of the text based on what works best compositionally.
* Do not mechanically alternate image placement or force every section into an identical layout.

## Image Hierarchy

The following proportions refer to the width of the main content rail, not the entire page:

* Supporting images: approximately 20–30%.
* Balanced editorial images: approximately 35–45%.
* Prominent instructional images: approximately 50–65%.
* Full-width feature images: up to 100%.

These are flexible guidelines, not rigid dimensions. Exercise editorial judgment based on the image’s purpose, aspect ratio, educational importance and surrounding content.

Balanced editorial placement should be the default.

## Multiple Images

Where appropriate, two or more related images may be stacked vertically within a single editorial column alongside the text.

* Maintain consistent widths and aligned edges where appropriate.
* Give each image its own caption.
* Provide intentional, consistent spacing between images.
* Keep captions visually associated with their respective images.
* Balance the combined height of the entire image stack, including captions and spacing, against the accompanying text.

Images may also be arranged side by side when doing so facilitates comparison or improves understanding.

The goal is thoughtful composition, not a restriction on the number of images.

## Purposeful Exceptions

There can and should be exceptions when an image genuinely deserves greater prominence.

Examples include:

* Detailed scientific diagrams
* Anatomical illustrations
* Mathematical models and graphs
* Maps
* Annotated cross-sections
* Complex processes
* Meaningful visual comparisons
* Particularly important photographs

In these situations, the image may be the primary vehicle for learning rather than simply supporting the text.

Do not reduce an important instructional image to the point where labels or details become difficult to read merely to satisfy a layout rule.

Equally, do not enlarge an image simply because it is attractive or available at a high resolution.

Where appropriate, provide an accessible click-to-enlarge option without compromising the default page composition.

## Responsive Behaviour

Compositions must adapt intelligently to desktop, tablet and mobile screens.

When there is insufficient width for a balanced side-by-side arrangement, allow images and text to reflow naturally into a single-column layout.

Preserve the logical reading order, image proportions, caption associations and comfortable spacing across all devices.

## Implementation

Implement these standards through reusable shared components and CSS rather than creating individual, page-specific solutions.

Inspect the existing design system and preserve our established visual identity, typography, navigation, content hierarchy and page structure.

Review existing instructional pages and apply these principles wherever image placement can be improved. All future instructional content must follow these same standards.

## Quality Assurance

Review the actual rendered pages, rather than simply confirming that the CSS has been implemented.

For every image or image group, consider:

* Does it enhance the student’s understanding?
* Is its size justified by its educational importance?
* Does it feel naturally integrated into the surrounding content?
* Are its proportions balanced against the adjacent text?
* Are the captions properly positioned?
* Is the spacing intentional and consistent?
* Does the layout work equally well across different screen sizes?
* Would a different composition improve the overall page?

Use the attached visual reference guide as the standard for evaluating these decisions.

The objective is consistency of design philosophy, not uniformity of layout. I want every page to feel individually and thoughtfully composed within a cohesive, premium educational website.

---

## How Grade 5 implements it (notes for builders)

Everything below is our implementation notes, not Daniel's text.

- **Shared component:** `extras.learn_with_photo()` and `extras.photo_side()` in `scripts/extras.py`, styled in `site/assets/grade5.css` ("Editorial image placement"). Lessons only supply the `photos` key. Do not add per-page image CSS.
- **Default (balanced editorial):** the first photo becomes a figure, picture plus caption plus credit, beside the first plain-text Learn It idea(s) at about 38% of the rail. It steps down to about 30% or 25% (supporting) when the text beside it is short, and to about 30% for portrait photos. It is never cropped or stretched. Ideas that have their own diagram keep the full rail.
- **Sides:** left or right is chosen per lesson (set `photo_side` on the lesson to force one), not alternated.
- **Narrow screens:** one column, with the figure after the first idea.
- **Second photo:** a compact card after Learn It ("See the real thing"), for a different angle only.
- **Prominent or feature images:** set `"big": true` on the photo for a full-width card. Use it only for the exceptions listed above, and say why in the PR.
- **Not covered by this rule:** hero and unit banners, character chat portraits, interactive graphics, resource cards, share images.
- **Sourcing:** Public domain, CC0, CC BY or CC BY-SA from Wikimedia Commons, at least 480px wide, credited under the photo, no identifiable children. Check the picture by eye before writing alt text.
- **QA:** look at the real rendered page at desktop, iPad and phone widths. Save before and after screenshots to `/mnt/project-files/grade5/photo-size-check/`.
