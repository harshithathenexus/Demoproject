package com.usermgmt.config;

import com.usermgmt.entity.Role;
import com.usermgmt.entity.User;
import com.usermgmt.repository.UserRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.ApplicationArguments;
import org.springframework.boot.ApplicationRunner;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Component;

@Component
public class DataInitializer implements ApplicationRunner {

    private static final Logger logger = LoggerFactory.getLogger(DataInitializer.class);

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private PasswordEncoder passwordEncoder;

    @Override
    public void run(ApplicationArguments args) throws Exception {
        // Create default admin user if no admin exists
        if (!userRepository.existsByRole(Role.ADMIN)) {
            User admin = new User();
            admin.setUsername("admin");
            admin.setEmail("admin@usermgmt.com");
            admin.setPassword(passwordEncoder.encode("admin123"));
            admin.setFirstName("System");
            admin.setLastName("Administrator");
            admin.setPhoneNumber("0000000000");
            admin.setRole(Role.ADMIN);
            admin.setIsActive(true);

            userRepository.save(admin);

            logger.info("====================================");
            logger.info("DEFAULT ADMIN USER CREATED:");
            logger.info("Username: admin");
            logger.info("Password: admin123");
            logger.info("====================================");
        } else {
            logger.info("Admin user already exists");
        }
    }
}
