# landing/views.py
from django.shortcuts import render

def index(request):
    # Tất cả nội dung văn bản được định nghĩa ở đây
    context = {
        'hero_title': "Wetech hiểu vấn đề của bạn, giải pháp của chúng tôi đáp ứng được kỳ vọng của bạn.",
        
        'about_text': [
            "Những tâm huyết công nghệ kiến tạo tương lai số.",
            "Chúng tôi là đội ngũ phát triển phần mềm đứng sau MeetFlow, Notiq, Vista, OptiSync, OpsMind và VERA — những giải pháp thông minh giúp doanh nghiệp kết nối, quản lý và phát triển hiệu quả hơn.",
            "Từ trợ lý AI cho cuộc họp đến hệ thống ERP toàn diện, chúng tôi không ngừng sáng tạo để đơn giản hóa sự phức tạp, nâng tầm hiệu suất và mang đến trải nghiệm số hoàn hảo cho doanh nghiệp.",
            "Cùng nhau, chúng ta biến ý tưởng thành công nghệ của tương lai."
        ],
        
        'services': [
            {
                'name': 'MeetFlow', 
                'desc': 'Trợ lý AI cuộc họp', 
                'img': 'landing/images/service-meetflow.jpg' # Tên file ảnh (xem Bước 7)
            },
            {
                'name': 'Notiq', 
                'desc': 'OCR văn bản scan camera', 
                'img': 'landing/images/service-notiq.jpg'
            },
            {
                'name': 'Vista', 
                'desc': 'Website Catalogue', 
                'img': 'landing/images/service-vista.jpg'
            },
        ],
        
        'partners': [
            {
                'name': 'THEVAN', 
                'img': 'landing/images/partner-thevan.png' # Tên file ảnh
            },
            {
                'name': 'AMG LAND', 
                'img': 'landing/images/partner-amg.png'
            },
        ],
        
        'contact_info': {
            'company_name': 'CÔNG TY TNHH WETECHX (WETECHX LIMITED LIABILITY COMPANY; WETECHX)',
            'mst': '1801808256',
            'established_date': '14/10/2025',
            'address': '140/30C Lý Tự Trọng, Phường Ninh Kiều, Thành phố Cần Thơ, Việt Nam',
            'phone': '0766 909 050',
            'email': 'wetechthevanorg@gmail.com'
        },
        
        'footer_text': '© 2025 WETECH. All rights reserved.'
    }
    
    # Render file 'index.html' và gửi 'context' vào
    return render(request, 'landing/index.html', context)