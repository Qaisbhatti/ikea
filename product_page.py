import json
import requests
from bs4 import BeautifulSoup

def fetch_data(url):

    cookies = {
        'ikea_geo': 'PK',
        'OptanonAlertBoxClosed': '2025-07-14T12:25:16.534Z',
        'OptanonConsent': 'isGpcEnabled=0&datestamp=Mon+Jul+14+2025+17%3A25%3A16+GMT%2B0500+(Pakistan+Standard+Time)&version=202505.2.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=8e19d7f7-0354-43c4-af34-e6403568285f&interactionCount=1&isAnonUser=1&landingPath=NotLandingPage&groups=1%3A1%2C2%3A1%2C3%3A1%2C4%3A1&intType=1',
        'ikexp_id': '6d426f23-79f5-4a8c-b2db-a73a26d771f6',
        '__cf_bm': 'Bruyz.NsX.clXB56gwpBpVMZR8.HTut4_NWOJV03DDk-1752495859-1.0.1.1-91qN7U7kGsZSzdcJWKnyTq09wzSmoSkeEuygHaMWL_0T8HFu8cTnDASXM12yhKFeXSQUntEzWxq3MCeCEdIB3Nux70U6cBNoF0_w9Omc7o4',
        '_fbp': 'fb.1.1752495868355.853645117',
        '_cs_mk_ga': '0.7203574400449715_1752495868572',
        '_gcl_au': '1.1.1432772880.1752495870',
        '__exponea_etc__': 'ba1a2fcb-28a5-46e4-be35-c677108e3475',
        '_ga': 'GA1.1.1973955233.1752495871',
        'episod_id': '1752495871680.33f48aa6',
        '__exponea_time2__': '-0.20453763008117676',
        '_cs_ex': '1564668958',
        '_cs_c': '1',
        'ikea_cookieconsent_kw': '%7B%221%22%3Atrue%2C%222%22%3Atrue%2C%223%22%3Atrue%2C%224%22%3Atrue%7D',
        'FPGSID': '1.1752495872.1752496517.G-S4EX53B760.WWiEv7RyTz_1INA9_BOgIA',
        'episod_session_id': '1752495871681.7d4862a9.1.1752496523906',
        '_ga_S4EX53B760': 'GS2.1.s1752495871$o1$g1$t1752497472$j42$l0$h948641972',
    }

    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'accept-language': 'en-US,en;q=0.9',
        'priority': 'u=0, i',
        'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Google Chrome";v="138"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'none',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
        # 'cookie': 'ikea_geo=PK; OptanonAlertBoxClosed=2025-07-14T12:25:16.534Z; OptanonConsent=isGpcEnabled=0&datestamp=Mon+Jul+14+2025+17%3A25%3A16+GMT%2B0500+(Pakistan+Standard+Time)&version=202505.2.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=8e19d7f7-0354-43c4-af34-e6403568285f&interactionCount=1&isAnonUser=1&landingPath=NotLandingPage&groups=1%3A1%2C2%3A1%2C3%3A1%2C4%3A1&intType=1; ikexp_id=6d426f23-79f5-4a8c-b2db-a73a26d771f6; __cf_bm=Bruyz.NsX.clXB56gwpBpVMZR8.HTut4_NWOJV03DDk-1752495859-1.0.1.1-91qN7U7kGsZSzdcJWKnyTq09wzSmoSkeEuygHaMWL_0T8HFu8cTnDASXM12yhKFeXSQUntEzWxq3MCeCEdIB3Nux70U6cBNoF0_w9Omc7o4; _fbp=fb.1.1752495868355.853645117; _cs_mk_ga=0.7203574400449715_1752495868572; _gcl_au=1.1.1432772880.1752495870; __exponea_etc__=ba1a2fcb-28a5-46e4-be35-c677108e3475; _ga=GA1.1.1973955233.1752495871; episod_id=1752495871680.33f48aa6; __exponea_time2__=-0.20453763008117676; _cs_ex=1564668958; _cs_c=1; ikea_cookieconsent_kw=%7B%221%22%3Atrue%2C%222%22%3Atrue%2C%223%22%3Atrue%2C%224%22%3Atrue%7D; FPGSID=1.1752495872.1752496517.G-S4EX53B760.WWiEv7RyTz_1INA9_BOgIA; episod_session_id=1752495871681.7d4862a9.1.1752496523906; _ga_S4EX53B760=GS2.1.s1752495871$o1$g1$t1752497472$j42$l0$h948641972',
    }
    # url = 'https://www.ikea.com/kw/en/p/glostad-2-seat-sofa-knisa-dark-grey-50489012/'
    response = requests.get(
        url,
        cookies=cookies,
        headers=headers,
    )

    print(response)

    soup = BeautifulSoup(response.text, 'html.parser')


    find_json_tag = soup.find("div", {"class":"pip-product__subgrid product-pip js-product-pip"})['data-hydration-props']
    product_data = json.loads(find_json_tag)

    try:
        product_name = product_data['buyModule']['productName']
    except:
        product_name = ""

    try:
        product_number = product_data['buyModule']['productNumber']
    except:
        product_number = ""

    try:
        product_price = product_data['buyModule']['productPrice']
    except:
        product_price = ""

    try:
        description = product_data['productSummary']['description']
    except:
        description = ""

    try:
        sku = product_data['productSummary']['visibleItemNo']
    except:
        sku = ""

    images_list = []
    try:
        images = product_data['productGallery']['mediaList']
        for image in images:
            images_list.append(image['content']['url'])
    except:
        pass

    product_details = {}
    try:
        description_1 = product_data['productInformationSection']['productDetailsProps']['productDescriptionProps']['paragraphs']
        product_details.update({"description":description_1})

        designername = product_data['productInformationSection']['productDetailsProps']['productDescriptionProps']['designerName']
        product_details.update({"designername":designername})

        materials = product_data['productInformationSection']['productDetailsProps']['accordionObject']['materialsAndCare']['contentProps']['materials'][0]['materials']
        product_details.update({"materials":materials})

        care = product_data['productInformationSection']['productDetailsProps']['accordionObject']['materialsAndCare']['contentProps']['careInstructions'][0]['texts']
        product_details.update({"care":care})

        safety_list = []
        safety_and_compliance = product_data['productInformationSection']['productDetailsProps']['accordionObject']['safetyAndCompliance']['contentProps']['safetyAndCompliance']
        for safety in safety_and_compliance:
            safety_list.append(safety["text"])
        product_details.update({"safety_and_compliance":safety_list})
    except:
        pass


    measurements_list = []
    try:
        measurements = product_data['productInformationSection']['dimensionProps']['dimensions']
        for measure in measurements:
            measurements_list.append({"name":measure["name"], "measure":measure['measure']})
    except:
        pass

    packaging_list = []
    try:
        packaging_measurements = product_data['productInformationSection']['dimensionProps']['packaging']['contentProps']['packages'][0]['measurements'][0]
        for packaging in packaging_measurements:
            packaging_list.append({"type":packaging['type'],"measure":packaging['text']})
    except:
        pass

    try:
        in_store = product_data['availabilityGroup']['storeHeader']
    except:
        in_store = ""


    variationstyles_list = []
    try:
        variation_title = product_data['productStylePicker']['variationStyles'][0]['title']
    

        all_option = product_data['productStylePicker']['variationStyles'][0]['allOptions']
        for option in all_option:
            option_title = option['title']
            # print(option_title)
            option_url = option['url']
            option_image_url = option['image']['url']
            variationstyles_list.append({"variation_title":variation_title, "option_title":option_title, "option_url":option_url, "option_image_url":option_image_url})
    except:
        pass
    # print(variationstyles_list)

    
    all_data.append({
        "url":url,
        "product_name":product_name,
        "product_number":product_number,
        "product_price":product_price,
        "description":description,
        "sku":sku,
        "in_store":in_store,
        "images":images_list,
        "product_details":product_details,
        "product_measurements":measurements_list,
        "product_packaging":packaging_list,
        "variations":variationstyles_list
    })

    with open("ikea_sample_data.json", 'w', encoding='utf-8') as jj:
        json.dump(all_data, jj, indent=4)



if __name__ == "__main__":

    all_data = []

    with open("product_urls.json", 'r', encoding='utf-8') as j:
        urls = json.loads(j.read())
    for url in urls:
        fetch_data(url)






























# name_tag = soup.find("h1", {"class":"pip-price-module__name"})
# name = name_tag.text.strip() if name_tag else ""


# price_tag = soup.find("div",{"class":"pip-price-module__primary-currency-price"})
# price = price_tag.text.replace('KD',"").strip() if price_tag else ""

# images_list = []
# images_tag = soup.find("div",{'class':'pip-product-gallery__thumbnails'}).find_all("img")
# for images in images_tag:
#     images_list.append(images['src'])

# in_stock_tag = soup.find('strong',{"class":"pip-section__header"})
# in_stock = in_stock_tag.text.strip() if in_stock_tag else ""


# artical_number_tag = soup.find("span",{'class':"pip-product-identifier__value"})
# artical_number = artical_number_tag.text.strip() if artical_number_tag else ""

# description_tag = soup.find("p",{'class':"pip-product-summary__description"})
# description = description_tag.text.strip() if description_tag else ""




