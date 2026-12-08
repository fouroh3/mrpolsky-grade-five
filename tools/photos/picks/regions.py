P = {}
def add(slug, **k): P.setdefault(slug, []).append(k)
add('cordillera-region', file="Moraine Lake 17092005.jpg", w0=2048, h0=1536, credit="Gorgo", license="Public domain",
    alt="A turquoise lake in front of a row of jagged, snowy mountain peaks",
    caption="Moraine Lake in Banff National Park, Alberta, with the Valley of the Ten Peaks behind it.",
    notice="Look at how steep the peaks are. Mountains like these are what make the Cordillera different from the flat prairies next door.")
add('interior-plains-regions', file="Prairie Colors (6037721242).jpg", w0=2234, h0=1707, credit="Alan Levine", license="CC BY 2.0",
    alt="A yellow crop field under a huge blue sky with big white clouds",
    caption="Prairie farmland in the Interior Plains. The land is so flat that the sky takes up most of the picture.",
    notice="Count how much of the picture is sky. Flat land means you can see weather coming from far away.", pos='50% 70%')
add('canadian-shield-region', file="Killarney Provincial Park (Trees growing on a rock).jpg", w0=3264, h0=2448, credit="Natalia Wegrzyn", license="CC BY-SA 4.0",
    alt="Smooth grey bare rock in the foreground with a few pine trees, a calm lake and forest behind",
    caption="Bare rock, pine trees and a lake in Killarney Provincial Park, Ontario, on the edge of the Canadian Shield.",
    notice="Find the bare rock. Where the soil is thin, only a few plants can grow, and lakes fill the dips.")
add('great-lakes-and-st-lawrence-region', file="Sea Lion Arch and Sleeping Giant.jpg", w0=1121, h0=901, credit="Smokemob (edited by Fralambert)", license="CC BY 3.0",
    alt="A small rock arch standing in calm water, with forest and a long flat-topped ridge behind it",
    caption="Sea Lion Arch on Lake Superior. The flat-topped ridge in the distance is part of the Sleeping Giant, near Thunder Bay, Ontario.",
    notice="This is a lake, but it is so big you cannot see across it. Which of the Great Lakes is the biggest?")
add('atlantic-region', file="Peggys Cove - NS - Leuchtturm.jpg", w0=3685, h0=2470, credit="Taxiarchos228", license="CC BY-SA 3.0",
    alt="A white lighthouse with a red top standing on smooth granite rocks beside the ocean",
    caption="The lighthouse at Peggys Cove, Nova Scotia, on the Atlantic coast.",
    notice="Waves and weather have worn these rocks smooth. How would living beside the ocean change your day?")
add('arctic-region', file="Landscape just outside Pangnirtung, Nunavut.jpg", w0=3456, h0=2304, credit="Lindsay Nicole Terry", license="CC BY 2.0",
    alt="Wide, treeless Arctic land with low hills and small plants near water",
    caption="The land just outside Pangnirtung, Nunavut. There are no trees this far north.",
    notice="Spot a tree. You won't find one. It is too cold and the growing season is too short.")
