package com.usermgmt.integration;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.usermgmt.dto.SignupRequest;
import com.usermgmt.dto.UserUpdateRequest;
import com.usermgmt.repository.UserRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.MvcResult;

import static org.assertj.core.api.Assertions.assertThat;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

@SpringBootTest
@AutoConfigureMockMvc
@DisplayName("User CRUD Integration Tests")
class UserIntegrationTest {

    @Autowired
    private MockMvc mockMvc;

    @Autowired
    private ObjectMapper objectMapper;

    @Autowired
    private UserRepository userRepository;

    private String authToken;

    @BeforeEach
    void setUp() throws Exception {
        // Clean database
        userRepository.deleteAll();

        // Create and login a user to get auth token
        SignupRequest signupRequest = new SignupRequest();
        signupRequest.setUsername("testuser");
        signupRequest.setEmail("test@example.com");
        signupRequest.setPassword("Test@1234");
        signupRequest.setFirstName("Test");
        signupRequest.setLastName("User");
        signupRequest.setPhoneNumber("1234567890");

        MvcResult result = mockMvc.perform(post("/api/auth/signup")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(signupRequest)))
                .andReturn();

        String response = result.getResponse().getContentAsString();
        authToken = objectMapper.readTree(response).get("token").asText();
    }

    @Test
    @DisplayName("Should get current user successfully")
    void shouldGetCurrentUserSuccessfully() throws Exception {
        mockMvc.perform(get("/api/users/getUser")
                        .header("Authorization", "Bearer " + authToken))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.username").value("testuser"))
                .andExpect(jsonPath("$.email").value("test@example.com"))
                .andExpect(jsonPath("$.firstName").value("Test"))
                .andExpect(jsonPath("$.lastName").value("User"));
    }

    @Test
    @DisplayName("Should reject get user without authentication")
    void shouldRejectGetUserWithoutAuthentication() throws Exception {
        mockMvc.perform(get("/api/users/getUser"))
                .andExpect(status().isForbidden());
    }

    @Test
    @DisplayName("Should update user successfully")
    void shouldUpdateUserSuccessfully() throws Exception {
        // Given
        UserUpdateRequest updateRequest = new UserUpdateRequest();
        updateRequest.setEmail("updated@example.com");
        updateRequest.setFirstName("Updated");
        updateRequest.setLastName("Name");
        updateRequest.setPhoneNumber("9876543210");

        // When & Then
        mockMvc.perform(put("/api/users/updateUser")
                        .header("Authorization", "Bearer " + authToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(updateRequest)))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.email").value("updated@example.com"))
                .andExpect(jsonPath("$.firstName").value("Updated"))
                .andExpect(jsonPath("$.lastName").value("Name"))
                .andExpect(jsonPath("$.phoneNumber").value("9876543210"));

        // Verify changes persisted
        assertThat(userRepository.findByUsername("testuser"))
                .isPresent()
                .get()
                .hasFieldOrPropertyWithValue("email", "updated@example.com");
    }

    @Test
    @DisplayName("Should reject update with duplicate email")
    void shouldRejectUpdateWithDuplicateEmail() throws Exception {
        // Given - Create another user
        SignupRequest anotherUser = new SignupRequest();
        anotherUser.setUsername("anotheruser");
        anotherUser.setEmail("another@example.com");
        anotherUser.setPassword("Test@1234");
        anotherUser.setFirstName("Another");
        anotherUser.setLastName("User");

        mockMvc.perform(post("/api/auth/signup")
                .contentType(MediaType.APPLICATION_JSON)
                .content(objectMapper.writeValueAsString(anotherUser)));

        // When - Try to update to existing email
        UserUpdateRequest updateRequest = new UserUpdateRequest();
        updateRequest.setEmail("another@example.com");

        // Then
        mockMvc.perform(put("/api/users/updateUser")
                        .header("Authorization", "Bearer " + authToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(updateRequest)))
                .andExpect(status().isConflict())
                .andExpect(jsonPath("$.message").value("Email already exists: another@example.com"));
    }

    @Test
    @DisplayName("Should delete own account successfully")
    void shouldDeleteOwnAccountSuccessfully() throws Exception {
        mockMvc.perform(delete("/api/users/deleteMyAccount")
                        .header("Authorization", "Bearer " + authToken))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.message").value("Account deleted successfully"));

        // Verify user was deleted
        assertThat(userRepository.findByUsername("testuser")).isEmpty();
    }

    @Test
    @DisplayName("Should reject delete without authentication")
    void shouldRejectDeleteWithoutAuthentication() throws Exception {
        mockMvc.perform(delete("/api/users/deleteMyAccount"))
                .andExpect(status().isForbidden());
    }

    @Test
    @DisplayName("Should get all users")
    void shouldGetAllUsers() throws Exception {
        // Create additional user
        SignupRequest secondUser = new SignupRequest();
        secondUser.setUsername("seconduser");
        secondUser.setEmail("second@example.com");
        secondUser.setPassword("Test@1234");
        secondUser.setFirstName("Second");
        secondUser.setLastName("User");

        mockMvc.perform(post("/api/auth/signup")
                .contentType(MediaType.APPLICATION_JSON)
                .content(objectMapper.writeValueAsString(secondUser)));

        // Get all users
        mockMvc.perform(get("/api/users/getAllUsers")
                        .header("Authorization", "Bearer " + authToken))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.length()").value(2));
    }
}
