
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .serializers import (
    AIChatSerializer,
    TicketClassificationSerializer,
    AISolutionSerializer,
    AIAgentReplySerializer
)

from .services import (
    generate_ai_response,
    classify_ticket_category,
    generate_ticket_solutions,
    generate_agent_reply
)

from .permissions import IsAgentOrAdmin
from apps.categories.models import Category


# AI Customer Chat API
class AIChatAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = AIChatSerializer(data=request.data)

        if serializer.is_valid():
            prompt = serializer.validated_data['prompt']

            ai_response = generate_ai_response(prompt)

            return Response(
                {
                    "success": True,
                    "question": prompt,
                    "answer": ai_response
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "success": False,
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )


# AI Ticket Classification API
class AITicketClassificationAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):

        if request.user.role != "CUSTOMER":
            return Response(
                {
                    "error": "Only customers can request category suggestions."
                },
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = TicketClassificationSerializer(
            data=request.data
        )

        if serializer.is_valid():
            complaint = serializer.validated_data["complaint"]

            category_name = classify_ticket_category(complaint)

            category = Category.objects.filter(
                name=category_name,
                is_active=True
            ).first()

            return Response(
                {
                    "success": True,
                    "complaint": complaint,
                    "suggested_category": (
                        category.name if category else None
                    ),
                    "suggested_category_id": (
                        category.id if category else None
                    )
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "success": False,
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )


# AI Suggested Solutions API
class AISolutionAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = AISolutionSerializer(data=request.data)

        if serializer.is_valid():
            complaint = serializer.validated_data["complaint"]

            solutions = generate_ticket_solutions(complaint)

            return Response(
                {
                    "success": True,
                    "complaint": complaint,
                    "suggested_solutions": solutions
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "success": False,
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )


# AI Agent Reply API
class AIAgentReplyAPIView(APIView):
    permission_classes = [IsAgentOrAdmin]

    def post(self, request):
        serializer = AIAgentReplySerializer(data=request.data)

        if serializer.is_valid():
            complaint = serializer.validated_data["complaint"]

            suggested_reply = generate_agent_reply(complaint)

            return Response(
                {
                    "success": True,
                    "complaint": complaint,
                    "suggested_reply": suggested_reply
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "success": False,
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )
